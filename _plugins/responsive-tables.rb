# frozen_string_literal: true

# Wrap every content table in a scroll container so wide tables scroll inside
# their own box on small screens instead of squeezing words or pushing the page
# sideways. Styles: assets/css/editorial.css (search ".ed-table").
#
# Only bare kramdown tables (`<table>` with no attributes) are wrapped; syntax
# highlighting tables (`<table class="rouge-table">`) are left alone. Nested
# tables are handled by matching each opening tag with its own closing tag.
module ResponsiveTables
  OPEN_TAG  = /<table(?=[\s>])[^>]*>/
  WRAP_OPEN = '<div class="ed-table" role="region" tabindex="0" aria-label="Table">'

  module_function

  def wrap(html)
    return html unless html.include?('<table>')

    out = +''
    pos = 0
    while (start = html.index('<table>', pos))
      close = matching_close(html, start)
      break unless close

      stop = close + '</table>'.length
      out << html[pos...start] << WRAP_OPEN << html[start...stop] << '</div>'
      pos = stop
    end
    out << html[pos..]
  end

  # Index of the "</table>" that closes the table opened at `start`.
  def matching_close(html, start)
    depth = 0
    i = start
    while i
      next_open  = html.index(OPEN_TAG, i + 1)
      next_close = html.index('</table>', i + 1)
      return nil unless next_close

      if next_open && next_open < next_close
        depth += 1
        i = next_open
      else
        return next_close if depth.zero?

        depth -= 1
        i = next_close
      end
    end
  end
end

# Posts are documents too, so :documents covers them (listing :posts as well
# would wrap every post table twice).
Jekyll::Hooks.register [:pages, :documents], :post_render do |doc|
  next unless doc.output_ext == '.html' && doc.output

  doc.output = ResponsiveTables.wrap(doc.output)
end
