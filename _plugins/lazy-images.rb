# frozen_string_literal: true
#
# Post images: load lazily and reserve their space.
#
# Kramdown renders `![alt](src)` as a bare <img>, so every screenshot in a
# post was downloaded on page open (the HTB walkthroughs fetched ~10 MB up
# front). After each post renders, this hook adds to every <img> that lacks
# them:
#   loading="lazy" decoding="async"   -> fetched only when scrolled near
#   width / height                    -> read from the local file, so the page
#                                        doesn't jump as images arrive (and TOC
#                                        jumps land in the right place)
# Only local images under the site source are measured; remote ones just get
# the lazy attributes. Header parsing covers PNG, JPEG, GIF and WebP.

module LazyImages
  module_function

  def dimensions(path)
    File.open(path, 'rb') do |f|
      head = f.read(32) || ''
      if head.start_with?("\x89PNG".b)
        return head[16, 8].unpack('NN')
      elsif head.start_with?('GIF8')
        return head[6, 4].unpack('vv')
      elsif head[0, 4] == 'RIFF' && head[8, 4] == 'WEBP'
        return webp(head, f)
      elsif head.start_with?("\xFF\xD8".b)
        return jpeg(f)
      end
    end
    nil
  rescue StandardError
    nil
  end

  def jpeg(f)
    f.seek(2)
    loop do
      marker = f.read(2)
      return nil if marker.nil? || marker.bytesize < 2 || marker.getbyte(0) != 0xFF
      code = marker.getbyte(1)
      len = f.read(2)&.unpack1('n')
      return nil unless len
      if (0xC0..0xCF).cover?(code) && ![0xC4, 0xC8, 0xCC].include?(code)
        f.read(1) # precision
        h, w = f.read(4).unpack('nn')
        return [w, h]
      end
      f.seek(len - 2, IO::SEEK_CUR)
    end
  end

  def webp(head, f)
    f.seek(12)
    chunk = f.read(4)
    data = f.read(26) || ''
    case chunk
    when 'VP8 ' then data[14, 4].unpack('vv').map { |v| v & 0x3FFF }
    when 'VP8L'
      b = data[5, 4].unpack1('V')
      [(b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1]
    when 'VP8X'
      w = data[8, 3].unpack('C3')
      h = data[11, 3].unpack('C3')
      [w[0] | (w[1] << 8) | (w[2] << 16), h[0] | (h[1] << 8) | (h[2] << 16)].map { |v| v + 1 }
    end
  end

  def process(html, site)
    @cache ||= {}
    html.gsub(/<img\b[^>]*>/i) do |tag|
      next tag if tag.include?('data-no-lazy')
      out = tag.dup
      out.sub!(/<img\b/i, '<img loading="lazy"') unless out =~ /\sloading=/i
      out.sub!(/<img\b/i, '<img decoding="async"') unless out =~ /\sdecoding=/i
      if out !~ /\swidth=/i && (src = out[/\ssrc="([^"]+)"/i, 1]) && src.start_with?('/') && !src.start_with?('//')
        rel = src.split(/[?#]/).first.sub(%r{\A#{Regexp.escape(site.baseurl.to_s)}}, '')
        file = File.join(site.source, rel)
        dims = (@cache[file] ||= (File.file?(file) ? dimensions(file) : nil) || :none)
        out.sub!(/<img\b/i, %(<img width="#{dims[0]}" height="#{dims[1]}")) if dims.is_a?(Array)
      end
      out
    end
  end
end

Jekyll::Hooks.register :posts, :post_convert do |doc|
  doc.content = LazyImages.process(doc.content, doc.site) if doc.content.include?('<img')
end
