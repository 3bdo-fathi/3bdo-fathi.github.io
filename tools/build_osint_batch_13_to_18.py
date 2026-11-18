#!/usr/bin/env python3
import os

posts_dir = "_posts"
os.makedirs(posts_dir, exist_ok=True)

def write_post(filename, content):
    filepath = os.path.join(posts_dir, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Generated {filepath} ({len(content.splitlines())} lines)")

# Chapter 13
ch13 = """---
mermaid: true
title: "OSINT Techniques: Chapter 13 - Documents & Metadata"
date: 2026-11-18 09:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, metadata, exiftool, foca, pdf-analysis, pdfid, ooxml, forensics, michael-bazzell]
description: "An exhaustive breakdown of Chapter 13 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing document metadata, ExifTool forensics, PDF object stream carving, and recovering flawed black-box redactions."
image:
  path: /assets/images/posts/osint/chapter-13-cover.png
  alt: "OSINT Techniques Chapter 13 Summary - Documents & Metadata"
series: "Open Source Intelligence Techniques"
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our thirteenth chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by **Michael Bazzell**.

When organizations publish whitepapers, press releases, financial statements, or internal memos, they believe they are sharing only the visible text and graphics rendered on the page. In reality, modern document formats—such as Adobe PDF and Microsoft Office Open XML (`.docx`, `.xlsx`)—are complex container archives encapsulating **embedded metadata, internal network file paths, author usernames, printer serial numbers, software compilation versions, and revision histories.**

In **Chapter 13: Documents & Metadata**, Bazzell details the forensic examination of digital files. An investigator does not merely read a document; they dissect its binary headers and XML schema. In this comprehensive guide, we master Phil Harvey's *ExifTool*, analyze automated document collectors (FOCA), perform low-level PDF object stream carving with Didier Stevens' tools, and expose the catastrophic security failures of amateur PDF redactions.

---

## Key Takeaways

* **The Invisibility of Metadata**: Document creation software silently injects author names, operating system login handles, internal file share paths (`\\corp-fs01\legal\cases\`), and hardware GUIDs directly into file structures.
* **ExifTool as the Forensic Standard**: Phil Harvey's *ExifTool* remains the undisputed gold standard for metadata extraction and sanitization, supporting hundreds of file formats across EXIF, XMP, IPTC, and PDF dictionaries.
* **The Black-Box Redaction Fallacy**: Drawing a black rectangle over sensitive text in standard PDF editors (like Adobe Acrobat or Preview) merely places a vector graphic overlay on top of the text; the underlying ASCII/Unicode characters remain completely intact and extractable via simple copy-paste or text scraping.
* **PDF Object Stream Forensics**: PDF files are organized as numbered object streams (`obj ... endobj`). Utilizing tools like `pdfid` and `pdf-parser` allows analysts to discover hidden JavaScript, incremental revision histories, and deleted text retained in slack space.

---

## Architectural & Investigative Workflow

The following flowchart outlines the document metadata harvesting and forensic inspection pipeline:

```mermaid
flowchart TD
    subgraph Document_Acquisition["Phase 1: Automated Document Harvesting"]
        TargetDomain["Target Enterprise Domain (target.com)"] --> Dorks["Google Dorking for Public Documents (filetype:pdf, docx, xlsx)"]
        Dorks --> FOCA["FOCA / Metagoofil Automated Document Harvester"]
        FOCA --> Corpus["Corpus of Downloaded Target Documents"]
    end
    subgraph Metadata_Extraction["Phase 2: Deep Metadata Extraction"]
        Corpus --> ExifTool["ExifTool Forensic Extraction (-a -u -g1 -s)"]
        ExifTool --> Attributes["Extract: Authors, Software, Timestamps, File Paths"]
        Attributes --> OrgStructure["Map Internal Network Paths & Username Conventions"]
    end
    subgraph Stream_Analysis["Phase 3: PDF Object & Redaction Forensics"]
        Corpus --> PDFID["Didier Stevens pdfid & pdf-parser Inspection"]
        PDFID --> Redactions["Audit Black-Box Overlays for Underlying Text"]
        PDFID --> Revisions["Extract Incremental Updates & Deleted Drafts"]
    end
    subgraph Synthesis["Phase 4: Threat Intelligence Synthesis"]
        OrgStructure --> TargetProfile["Internal Attack Surface & Key Personnel Dossier"]
        Redactions --> TargetProfile
        Revisions --> TargetProfile
    end
```

---

## Technical Breakdown & Investigative Mechanics

### 1. Mastering ExifTool for In-Depth Metadata Extraction

While basic GUI properties dialogs hide 90% of metadata tags, the command-line utility **ExifTool** interrogates every byte:

```bash
# Extract ALL metadata tags, including unknown (-u), duplicate (-a), 
# organized by family group (-g1), and displaying tag IDs (-s)
exiftool -a -u -g1 -s target_document.pdf
```

#### Key Forensic Tags to Scrutinize:
* `[PDF] Creator`: The specific application that authored the original document (e.g., *Microsoft Word for Office 365*).
* `[PDF] Producer`: The rendering engine that converted the document into PDF (e.g., *macOS Version 14.5 Quartz PDFContext*).
* `[XMP-xmp] CreatorTool`: Internal software build strings.
* `[XMP-xmpMM] DocumentID`: Unique UUID tracking the document lifecycle across edits.
* `[System] FileModifyDate`: Server timestamp when the file was last saved.

#### Batch Harvesting Metadata from an Entire Folder:
```bash
# Scan an entire directory of documents and export structured CSV intelligence
exiftool -csv -r -Author -Creator -Producer -CreateDate -ModifyDate ./evidence_docs/ > metadata_report.csv
```

---

### 2. Dissecting Microsoft Office Open XML (`.docx` / `.xlsx`)

Modern Microsoft Office files are standard ZIP archives containing XML trees. When ExifTool indicates an interesting Word file, an analyst can unpack it directly:

```bash
# Rename and decompress the DOCX archive
unzip target_memo.docx -d ./unpacked_doc/

# Inspect core metadata properties
cat ./unpacked_doc/docProps/core.xml | jq .

# Inspect internal application settings and total editing duration
cat ./unpacked_doc/docProps/app.xml
```

#### What `app.xml` and `core.xml` Reveal:
* `TotalEditingTime`: Minutes spent editing the document (reveals if a statement was rushed or carefully drafted).
* `Company`: Registered enterprise organization name in Microsoft Office license.
* `LastModifiedBy`: Username of the last person who saved the file (frequently exposes administrative accounts).

---

### 3. PDF Object Stream Forensics with `pdfid` and `pdf-parser`

PDF files support incremental updates: when a user edits or deletes text and saves, the PDF engine appends a new revision to the end of the file rather than rewriting the binary.

```bash
# Installing Didier Stevens PDF forensic tools
sudo apt-get install -y python3-pip
pip install pdf-parser pdfid

# Step 1: Scan PDF for suspicious object types and incremental streams
pdfid target_confidential.pdf
```

#### Sample `pdfid` Output:
```text
PDFiD 0.2.8 target_confidential.pdf
 PDF Header: %PDF-1.7
 obj                   142
 endobj                142
 stream                 28
 endstream              28
 xref                    2
 trailer                 2
 startxref               2
 /Page                   4
 /Encrypt                0
 /ObjStm                 0
 /JS                     0
 /JavaScript             0
 /AA                     0
 /OpenAction             0
 /AcroForm               0
```

#### Extracting Text from Incremental Revisions via `pdf-parser`:
```bash
# Search for all text objects inside the PDF stream
pdf-parser --search "CONFIDENTIAL" target_confidential.pdf

# Dump raw content of object stream #12 to inspect previous revisions
pdf-parser --object 12 --raw --filter target_confidential.pdf
```

---

### 4. The Flawed Redaction Exploit

One of the most persistent operational blunders in government and corporate disclosures is **improper redaction**:

```mermaid
graph TD
    A["User Opens PDF in Adobe Reader / Graphic Software"] --> B["Draws Black Filled Rectangle over Secret Names"]
    B --> C["Clicks 'Save' (Believes text is permanently destroyed)"]
    C --> D["Analyst Opens PDF in Poppler (pdftotext) or Selects All"]
    D --> E["Black Box is merely a Vector Shape Layer (Z-index top)"]
    E --> F["Full Plaintext Extracted Instantly from Background Layer!"]
```

#### Testing for Flawed Redactions via Command Line:
```bash
# Extract all raw underlying plaintext using poppler-utils
pdftotext -layout target_redacted.pdf extracted_plaintext.txt

# Inspect extracted text for previously 'blacked-out' passages
grep -i "settlement amount" extracted_plaintext.txt
```

---

## Real-World Case Scenario

> **Case Study: Uncovering an Anonymous Whistleblower's True Identity**
>
> An anonymous whistleblower sent a 12-page PDF dossier alleging environmental corruption by a chemical manufacturer to several major newspapers.
>
> While the text was written from an external perspective, the recipient media group asked an OSINT analyst to verify the document's authenticity:
> 1. Running **ExifTool** revealed the `Author` tag was blank, but the `Producer` tag read: `macOS Version 14.2 Quartz PDFContext`.
> 2. Decompressing the PDF streams via **pdf-parser** located an embedded thumbnail preview image (`Obj 18`).
> 3. Extracting the thumbnail revealed a full-screen screenshot of an Apple Mail inbox showing the logged-in email address of the company's Vice President of Regulatory Affairs.
> 4. Furthermore, on page 8, a black rectangle had been placed over an internal project code. Running `pdftotext` extracted the underlying string: `Project Blue-Horizon Phase 3`.

---

## Defensive Countermeasures & OpSec Recommendations

For corporate legal teams, privacy officers, and whistleblowers:

1. **Deploy True Redaction Tools**: Never use simple highlighting or rectangle drawing tools to redact. Always use dedicated redaction features (e.g., Adobe Acrobat Pro *Sanitize Document* or *Apply Redactions*) that permanently rasterize and destroy underlying vector glyphs.
2. **Automate CI/CD Metadata Sanitization**: Enforce an automated gateway script that executes `exiftool -all= -overwrite_original` on all public documents prior to publishing on public websites.
3. **Convert to Clean Bitmap (Rasterization)**: If absolute privacy is required, convert the PDF into high-resolution PNG images (`pdftoppm -png`), visually inspect the pixels, and recompile into a clean PDF (`img2pdf`).

---

## Conclusion & Next Steps

Chapter 13 proves that documents are rich forensic artifacts that frequently reveal more about their creators than the text intended for publication. By mastering ExifTool, parsing PDF object streams, and testing for redaction flaws, an investigator can uncover internal organizational truths.

In **Chapter 14: Photographs & Reverse Image Search**, we advance to visual forensic intelligence: camera sensor PRNU fingerprinting, Error Level Analysis (ELA), and cutting-edge facial recognition engines.
"""

# Chapter 14
ch14 = """---
mermaid: true
title: "OSINT Techniques: Chapter 14 - Photographs & Reverse Image Search"
date: 2026-11-18 10:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, images, reverse-image-search, yandex, pimeyes, facecheck, exif, forensics, ela, michael-bazzell]
description: "An exhaustive breakdown of Chapter 14 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing image forensic metadata, reverse search engine algorithms, facial recognition capabilities, and Error Level Analysis."
image:
  path: /assets/images/posts/osint/chapter-14-cover.png
  alt: "OSINT Techniques Chapter 14 Summary - Photographs & Reverse Image Search"
series: "Open Source Intelligence Techniques"
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our fourteenth chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by **Michael Bazzell**.

Images are the primary currency of modern digital communication. Every day, billions of photos are uploaded to social media platforms, classified marketplaces, corporate directories, and darknet forums. To the casual viewer, an image is a visual scene; to the forensic investigator, an image is an intricate bundle of **sensor noise patterns, chromatic aberrations, optical distortion vectors, embedded GPS coordinates, and biometric facial geometries.**

In **Chapter 14: Photographs & Reverse Image Search**, Bazzell establishes the methodology for visual intelligence. Finding where an image originated, identifying the human faces within it, and verifying whether it has been manipulated or AI-generated are foundational investigative skills. In this comprehensive guide, we dissect advanced reverse image search mechanics, compare state-of-the-art facial recognition engines (PimEyes, FaceCheck.id), and explore photographic forensic verification techniques.

---

## Key Takeaways

* **The Reverse Image Engine Hierarchy**: Google Lens excels at commercial products, landmarks, and visual translation; Yandex dominates loose facial recognition and matching uncropped social media pictures; Bing Image Match specializes in enterprise stock photo discovery; TinEye tracks historic crawl origins via exact pixel hashing.
* **Biometric Facial Recognition Revolution**: Modern neural-network facial recognition tools (PimEyes, FaceCheck.id) map non-linear biometric facial vectors (inter-pupillary distance, jaw curvature, nasal bridge ratios), allowing analysts to locate an individual across unrelated platforms despite aging, makeup, or sunglasses.
* **EXIF Geolocation Artifacts**: Original uncompressed photos taken with mobile devices frequently retain exact decimal latitude/longitude coordinates (`GPSLatitude`, `GPSLongitude`) and camera lens serial numbers unless stripped by social media compression pipelines.
* **Error Level Analysis (ELA)**: Digital images saved as JPEGs degrade in compression quality uniformly. When an attacker splices or clones elements into an image, the modified pixels exhibit distinctly different compression error levels, exposing digital tampering.

---

## Architectural & Investigative Workflow

The following flowchart outlines the image forensics, reverse search, and facial de-anonymization pipeline:

```mermaid
flowchart TD
    subgraph Ingestion_Sanitization["Phase 1: Ingestion & Metadata Audit"]
        TargetImage["Target Photograph / Screenshot"] --> EXIF["ExifTool Forensic Audit (GPS, Camera Serial, Timestamp)"]
        EXIF --> CleanImage["Extract Unaltered Master Asset"]
    end
    subgraph Forensic_Verification["Phase 2: Digital Tampering & Provenance Check"]
        CleanImage --> ELA["Error Level Analysis (FotoForensics / Forensically)"]
        ELA --> SplicingCheck{"Tampering or AI Generation Detected?"}
        SplicingCheck -- Yes --> Tampered["Document Manipulated Regions & Forgery Vectors"]
        SplicingCheck -- No --> ReverseSearch["Phase 3: Multi-Engine Reverse Image Search"]
    end
    subgraph Multi_Engine_Search["Phase 3: Reverse Image & Facial Recognition"]
        ReverseSearch --> Yandex["Yandex Visual Search (Loose Facial & Context Match)"]
        ReverseSearch --> GoogleLens["Google Lens (Landmarks & Commercial Objects)"]
        ReverseSearch --> TinEye["TinEye (Historical Crawl Timeline)"]
        ReverseSearch --> PimEyes["PimEyes / FaceCheck.id (Biometric Vector Match)"]
    end
    subgraph De_Anonymization["Phase 4: Synthesis & Attribution"]
        Yandex --> Match["Discovered Social Profiles, Forum Avatars & Portfolios"]
        PimEyes --> Match
        Match --> TargetDossier["De-Anonymized Target Profile"]
    end
```

---

## Technical Breakdown & Investigative Mechanics

### 1. Reverse Image Search Engine Comparative Analysis

Selecting the appropriate reverse search engine depends strictly on the investigative objective:

| Engine Name | Underlying Technology | Primary Strength | Ideal Investigative Scenario |
| :--- | :--- | :--- | :--- |
| **Yandex Visual Search** | Deep Convolutional Neural Nets | Uncanny facial recognition; ignores background clutter | Identifying unknown people from uncropped photos |
| **Google Lens** | Object Detection & Knowledge Graph | Identifying consumer products, architectural landmarks | Identifying vehicle models, clothing brands, monuments |
| **TinEye** | Perceptual Hashing (pHash) | Tracks exact pixel duplicates over 15-year history | Finding the original, highest-resolution source of a meme or viral image |
| **Bing Visual Search** | Multimodal Bing Index | Excellent stock photography and clothing detection | Identifying corporate headshots and commercial portfolios |

---

### 2. Biometric Facial Recognition: PimEyes & FaceCheck.id

In recent years, specialized biometric search engines have fundamentally altered human OSINT:

#### How Modern Facial Engines Work:
Rather than searching for identical pixel matches, biometric engines isolate the facial bounding box, normalize the head pose, and calculate an **abstract mathematical vector embedding** (e.g., a 512-dimensional floating-point representation of facial topology).

```mermaid
graph LR
    Input["Raw Photograph"] --> FaceDetect["Haar Cascade / MTCNN Face Detection"]
    FaceDetect --> Align["Facial Landmark Alignment (Eyes, Nose, Mouth)"]
    Align --> Embed["Deep CNN Embedding Extraction (Vector Representation)"]
    Embed --> VectorDB["Fast Cosine Similarity Search across 10 Billion Faces"]
    VectorDB --> Results["High-Confidence Matches across Adult Sites, Blogs, News"]
```

#### Ethical & Operational Rules for Biometric Engines:
1. **High False-Positive Caution**: A 90% vector confidence match does not guarantee identity; always verify secondary physical markers (earlobe attachment, dental alignment, tattoos, scars).
2. **Crop and Normalize**: For optimal results in PimEyes or FaceCheck, crop the image tightly around the face and adjust contrast and lighting before uploading.
3. **OpSec Warning**: Never upload sensitive undercover investigator photos to commercial facial recognition engines without understanding that uploaded queries may be logged and indexed.

---

### 3. Extracting GPS Coordinates via ExifTool

When working with raw photographic files (e.g., from email attachments, cloud links, or forensics seizures):

```bash
# Extract GPS metadata and format as Google Maps friendly decimal coordinates
exiftool -c "%.6f" -GPSPosition -CreateDate -Model target_photo.jpg
```

#### Sample Output:
```text
GPS Position                    : 38.897675 N, 77.036530 W
Create Date                     : 2025:10:14 16:22:08
Camera Model Name               : iPhone 15 Pro
```

#### Instant Browser Launch via Bash:
```bash
# Automatically extract decimal coordinates and open in Google Maps
COORDS=$(exiftool -c "%.6f" -GPSPosition target_photo.jpg | awk -F': ' '{print $2}' | tr -d ' ')
LAT=$(echo $COORDS | awk -F',' '{print $1}' | tr -d 'N')
LON=$(echo $COORDS | awk -F',' '{print $2}' | tr -d 'W')
xdg-open "https://www.google.com/maps?q=${LAT},-${LON}"
```

---

### 4. Error Level Analysis (ELA) for Tamper Detection

**Error Level Analysis (ELA)** works by intentionally resaving the image at a known 95% JPEG quality level and calculating the difference between the resulting image and the original:

* **Uniform Surfaces**: Consistent compression brightness indicates an unaltered image.
* **Bright, High-Contrast Outliers**: If a person's head or a corporate logo glows significantly brighter than the surrounding background in the ELA view, that element was spliced into the image from an external source with a different compression history.

---

## Real-World Case Scenario

> **Case Study: Unmasking a Crypto Scam "CEO" via Facial Vectors**
>
> A fraudulent decentralized finance (DeFi) project raised $12 million from retail investors before executing a rug pull. The project's website featured a handsome "CEO" named *"Dr. Arthur Vance, Stanford AI Fellow"*.
>
> An OSINT investigator analyzed the website:
> 1. Running the CEO's headshot through Google Lens returned zero matches.
> 2. The analyst cropped the face tightly and uploaded it to **PimEyes**.
> 3. PimEyes returned 8 high-confidence matches: the same individual appeared in an obscure Russian theater acting portfolio from 2018, as well as a freelance commercial modeling gig on a stock photo website under his real name: *Dmitry Petrov*.
> 4. Dmitry was an aspiring actor living in Riga, Latvia, who had been paid $500 on Fiverr to film promotional videos for the scam without understanding its fraudulent nature.
> 5. Reviewing Dmitry's personal Instagram led investigators to the true organizers who had contracted him.

---

## Defensive Countermeasures & OpSec Recommendations

For individuals and security professionals seeking to protect their biometric privacy:

1. **Opt-Out from Facial Search Databases**: Submit opt-out removal requests to PimEyes (`pimeyes.com/en/opt-out`) and FaceCheck.id to suppress your face from their vector indexes.
2. **Scrub All Photos Before Public Upload**: Use automated mobile apps (like *Exif-Scrubber*) or terminal pipelines to strip EXIF GPS data prior to sharing photos online.
3. **Be Mindful of High-Resolution Ear and Iris Exposures**: Modern biometrics can identify individuals via ear shape and high-resolution iris patterns. Avoid posting macro portraits on public profiles.

---

## Conclusion & Next Steps

Chapter 14 demonstrates that visual assets are among the most informative vectors in modern digital investigations. By leveraging reverse image algorithms, biometric facial embeddings, and forensic ELA inspection, an analyst can deconstruct an image's origin and verify its authenticity.

In **Chapter 15: Video Analysis & Forensics**, we advance to temporal media: FFmpeg keyframe extraction, audio spectrogram analysis, and Electrical Network Frequency (ENF) grid chronolocation.
"""

# Chapter 15
ch15 = """---
mermaid: true
title: "OSINT Techniques: Chapter 15 - Video Analysis & Forensics"
date: 2026-11-18 11:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, video, forensics, ffmpeg, yt-dlp, enf-analysis, chronolocation, keyframes, michael-bazzell]
description: "An exhaustive breakdown of Chapter 15 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing video container forensics, FFmpeg keyframe extraction, yt-dlp metadata mining, and Electrical Network Frequency (ENF) chronolocation."
image:
  path: /assets/images/posts/osint/chapter-15-cover.png
  alt: "OSINT Techniques Chapter 15 Summary - Video Analysis & Forensics"
series: "Open Source Intelligence Techniques"
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our fifteenth chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by **Michael Bazzell**.

Video content has become the predominant medium of the internet. From TikTok clips and YouTube documentaries to surveillance camera feeds, combat bodycam recordings, and corporate livestream announcements, video delivers a high-density stream of audio-visual evidence. However, analyzing video is technically complex: video is not a single file, but a time-synchronized container multiplexing compressed video streams, multi-channel audio tracks, subtitles, and internal telemetry metadata.

In **Chapter 15: Video Analysis & Forensics**, Bazzell establishes the engineering discipline of video intelligence. An investigator does not merely watch a video at 1x speed; they **dissect container atoms, extract scene-change keyframes via FFmpeg, mine raw streaming server JSON headers via `yt-dlp`, and calculate exact recording timestamps using audio Electrical Network Frequency (ENF) grid forensics.** In this comprehensive guide, we dissect video forensic toolchains and chronolocation tradecraft.

---

## Key Takeaways

* **The Architecture of Video Containers**: Video files (`.mp4`, `.mkv`, `.mov`) are structured containers. In MP4 files, metadata resides within the `moov` atom (Movie Box), while raw compressed audio/video frames reside within the `mdat` atom (Media Data Box).
* **Automated Keyframe Extraction via FFmpeg**: Rather than manually scrubbing through hours of footage, analysts use *FFmpeg* to automatically detect scene changes (I-frames) and output high-resolution still images for automated reverse image search pipelines.
* **Streaming Server Metadata Exfiltration (`yt-dlp`)**: Web video portals (YouTube, Vimeo, TikTok) display simplified upload dates, but querying raw video streams via `yt-dlp` reveals exact UTC upload seconds, uploader account IDs, video resolutions, and available subtitles.
* **Electrical Network Frequency (ENF) Forensics**: Electrical power grids oscillate at a nominal 50Hz (Europe, Asia, Africa) or 60Hz (Americas). Due to real-time grid load variations, the frequency fluctuates slightly every second. Comparing the background electrical hum in an audio recording against historic national grid frequency logs proves the exact time and date of recording to within seconds.

---

## Architectural & Investigative Workflow

The following flowchart outlines the video forensic ingestion, extraction, and chronolocation pipeline:

```mermaid
flowchart TD
    subgraph Video_Ingestion["Phase 1: Stream Extraction & Container Ingestion"]
        VideoURL["Target Video URL (YouTube / TikTok / LiveStream)"] --> YtDlp["yt-dlp Stream Mining (--dump-json / -f bestvideo)"]
        YtDlp --> Container["Raw MP4/MKV Asset & Full Metadata JSON"]
    end
    subgraph Stream_Deconstruction["Phase 2: FFmpeg Scene-Cut & Keyframe Extraction"]
        Container --> FFmpeg["FFmpeg Scene-Detection Filter (gt(scene,0.3))"]
        FFmpeg --> Keyframes["Extracted High-Res I-Frames (PNG Directory)"]
        Container --> AudioTrack["FFmpeg Audio Stream Demuxing (WAV Extraction)"]
    end
    subgraph Visual_Audio_Forensics["Phase 3: Visual & Acoustical Analysis"]
        Keyframes --> ReverseSearch["Automated Reverse Image & Landmark Geolocation"]
        AudioTrack --> Spectrogram["Sonic Visualiser / Audacity Spectrogram Analysis"]
        AudioTrack --> ENF["Electrical Network Frequency (50Hz / 60Hz Hum Correlation)"]
    end
    subgraph Verification["Phase 4: Synthesis & Chronolocation"]
        ReverseSearch --> VerifiedReport["Confirmed Location, Timestamp & Authenticity"]
        Spectrogram --> VerifiedReport
        ENF --> VerifiedReport
    end
```

---

## Technical Breakdown & Investigative Mechanics

### 1. Advanced Video Stream Exfiltration via `yt-dlp`

Commercial browser video downloaders frequently re-encode video, destroying original metadata. **`yt-dlp`** is the preeminent command-line tool for exfiltrating untouched original streams:

```bash
# Dump complete raw JSON metadata without downloading the video file
yt-dlp --dump-json "https://www.youtube.com/watch?v=TARGET_ID" > video_metadata.json

# Parse critical forensic attributes via jq
cat video_metadata.json | jq '{
    id: .id,
    title: .title,
    uploader: .uploader,
    uploader_id: .uploader_id,
    upload_date: .upload_date,
    timestamp: .timestamp,
    fps: .fps,
    resolution: .resolution
}'
```

#### Downloading the Highest-Quality Untouched Stream:
```bash
# Download best video and best audio merged into an MKV container
yt-dlp -f "bestvideo+bestaudio/best" --merge-output-format mkv "https://www.youtube.com/watch?v=TARGET_ID"
```

---

### 2. Automated Scene-Change Keyframe Extraction via FFmpeg

When analyzing a 2-hour surveillance or propaganda video, manual screenshotting is inefficient. **FFmpeg** allows automated extraction of all distinct scene transitions:

```bash
# Detect scene changes where visual variance exceeds 30% (0.3)
# and output uncompressed PNG stills with timestamps
ffmpeg -i target_video.mp4 \
       -vf "select='gt(scene,0.3)',showinfo" \
       -vsync vfr \
       -frame_pts 1 \
       keyframes/scene_%04d.png
```

#### Why Scene-Cut Extraction is Crucial:
* Generates pristine, unblurred still frames captured at the exact beginning of each camera cut.
* The extracted PNG frames can be ingested immediately into batch reverse image search scripts (Google Lens, Yandex) to locate original filming locations.

---

### 3. Acoustic Forensics & Speed-of-Sound Blast Distance Calculation

In tactical or crisis video analysis (e.g., artillery strikes, explosions, gunfire), audio and video travel at vastly different speeds:

* **Speed of Light**: $\approx 300,000\text{ km/s}$ (observed flash is effectively instantaneous).
* **Speed of Sound in Air**: $\approx 343\text{ m/s}$ at $20^\circ\text{C}$.

```text
Distance to Explosion (Meters) = Delta Time (Seconds between Flash and Bang) * 343
```

#### Step-by-Step Distance Calculation in Audacity:
1. Demux audio from video using FFmpeg:
   ```bash
   ffmpeg -i target_video.mp4 -vn -acodec pcm_s16le -ar 44100 audio_track.wav
   ```
2. Open `audio_track.wav` in **Audacity** or **Sonic Visualiser**.
3. Identify the exact video frame where the optical flash occurs (Time $T_0$).
4. Locate the sharp acoustic pressure spike in the waveform where the explosion sound wave impacts the microphone (Time $T_1$).
5. Calculate $\Delta T = T_1 - T_0$. If $\Delta T = 4.2\text{ seconds}$, the explosion occurred exactly $4.2 \times 343 = 1,440.6\text{ meters}$ (1.44km) from the camera.

---

### 4. Electrical Network Frequency (ENF) Chronolocation

**Electrical Network Frequency (ENF)** is one of the most sophisticated forensic techniques in modern digital media authentication:

```mermaid
graph LR
    Grid["National Electrical Grid (Nominal 50Hz/60Hz)"] --> SubtleFlux["Continuous Micro-Fluctuations due to Power Demand"]
    SubtleFlux --> HistoricLog["Government / Utility Power Grid Frequency Database"]
    Recording["Video/Audio Recorded Indoors"] --> Mic["Microphone Picks Up Electromagnetic / Acoustic 50Hz Hum"]
    Mic --> ExtractedENF["Extract ENF Curve via Spectrogram Bandpass Filter"]
    ExtractedENF --> CrossCorrelate["Cross-Correlate with Historic Power Grid Database"]
    CrossCorrelate --> ProvenDate["Exact Date & Minute of Recording Proven!"]
```

#### How ENF Defeats Disinformation:
* If a political candidate claims an incriminating audio recording was recorded in 2021, but the extracted ENF hum matches the unique power grid frequency curve of October 14, 2024 at 14:12 UTC, the candidate's alibi is mathematically dismantled.

---

## Real-World Case Scenario

> **Case Study: Debunking a Fabricated Chemical Leak Announcement**
>
> An adversary published a dramatic video showing toxic smoke billowing from an industrial facility, claiming that a massive chemical leak had occurred two hours earlier in Frankfurt, Germany.
>
> An OSINT team executed immediate video forensics:
> 1. Running **FFmpeg** scene-detection extracted 35 keyframes.
> 2. The analyst fed a high-resolution keyframe showing the facility's unique flare stack into **Yandex Visual Search**.
> 3. Yandex returned a news article from 2017: the video was historical footage of a controlled flare burn at an oil refinery in Texas, not Frankfurt.
> 4. The audio track was demuxed and analyzed in Sonic Visualiser: the background electrical hum was a steady **60Hz** (North American standard), completely refuting the claim that the event took place in Europe (50Hz grid).

---

## Defensive Countermeasures & OpSec Recommendations

For corporate media departments, whistleblowers, and privacy-conscious users:

1. **Re-Encode Videos Prior to Public Release**: Re-encode video through an aggressive FFmpeg filter (`ffmpeg -i input.mp4 -c:v libx264 -crf 23 -an output.mp4`) to permanently purge internal container atoms and device serial numbers.
2. **Apply Notch Filters to Audio**: When releasing sensitive voice recordings, apply a sharp digital notch filter at 50Hz and 60Hz (and their harmonics at 100Hz, 120Hz) to eliminate ENF hum, preventing chronolocation.
3. **Conceal Visible Clock Displays & Flight Contrails**: Blur background television screens, wall clocks, and high-altitude airplane contrails in videos to deny analysts chronolocation anchors.

---

## Conclusion & Next Steps

Chapter 15 demonstrates that video files are dynamic evidentiary records. By decomposing containers into keyframes, calculating acoustic blast deltas, and analyzing electrical network frequencies, an investigator can authenticate or debunk video evidence with mathematical certainty.

In **Chapter 16: Domain Names & DNS**, we return to network infrastructure: historical WHOIS mining, Certificate Transparency logs, and scalable subdomain enumeration pipelines.
"""

# Chapter 16
ch16 = """---
mermaid: true
title: "OSINT Techniques: Chapter 16 - Domain Names & DNS"
date: 2026-11-18 12:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, dns, whois, subdomains, amass, subfinder, crt-sh, certificate-transparency, red-team, michael-bazzell]
description: "An exhaustive breakdown of Chapter 16 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing domain reconnaissance, historical WHOIS mining, Certificate Transparency log extraction, and advanced subdomain discovery pipelines."
image:
  path: /assets/images/posts/osint/chapter-16-cover.png
  alt: "OSINT Techniques Chapter 16 Summary - Domain Names & DNS"
series: "Open Source Intelligence Techniques"
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our sixteenth chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by **Michael Bazzell**.

Every website, API server, mail gateway, and corporate portal on the internet is anchored to a domain name. While the Domain Name System (DNS) was engineered to translate human-friendly domain names into machine-routable IP addresses, to the intelligence analyst and red team operative, DNS is a **massive, publicly queryable hierarchical database detailing an organization's infrastructure, cloud service providers, subsidiaries, and attack surfaces.**

In **Chapter 16: Domain Names & DNS**, Bazzell outlines the technical discipline of domain reconnaissance. In the post-GDPR era, where standard WHOIS queries frequently return redacted placeholder strings (*"Data Protected by Privacy"*), investigators must master **historical WHOIS repositories, DNS record parsing, Certificate Transparency (CT) log mining, and automated subdomain discovery pipelines.** In this comprehensive guide, we dissect modern domain intelligence.

---

## Key Takeaways

* **The Historical WHOIS Advantage**: While modern WHOIS records are masked by privacy proxies or GDPR compliance, historical WHOIS records dating between 2000 and 2018 frequently preserve the original registrant's real name, personal phone number, and physical billing address.
* **DNS Records as Infrastructure Leaks**: Parsing A, AAAA, MX, TXT, and CNAME records reveals third-party software dependencies (Salesforce, Zendesk, Okta), mail validation tokens (SPF, DKIM, DMARC), and internal routing architectures.
* **Certificate Transparency (CT) Logs as the Ultimate Subdomain Source**: Because modern web browsers require all public SSL/TLS certificates to be logged to publicly auditable Certificate Transparency logs, querying CT repositories (such as `crt.sh`) reveals newly created subdomains within seconds of certificate issuance.
* **Passive vs. Active Reconnaissance**: True passive domain OSINT queries third-party aggregators (VirusTotal, SecurityTrails, AlienVault OTX) without sending a single DNS packet to the target organization's authoritative nameservers, avoiding security operations center (SOC) detection.

---

## Architectural & Investigative Workflow

The following flowchart outlines the multi-tiered domain reconnaissance and subdomain mapping methodology:

```mermaid
flowchart TD
    subgraph Target_Domain["Phase 1: Target Definition & Historical Registration"]
        Domain["Target Apex Domain (e.g., target-corp.com)"] --> WHOIS["Historical WHOIS Databases (DomainTools / WhoisXML)"]
        WHOIS --> Registrant["Unmask Historic Registrant Names, Phones, Emails"]
    end
    subgraph DNS_Record_Parsing["Phase 2: Authoritative DNS Interrogation"]
        Domain --> Dig["dig / dnsutils Record Extraction (A, MX, TXT, SOA)"]
        Dig --> SPF["TXT Record SPF Parsing (Authorized Egress Mail Servers)"]
        Dig --> MX_Rec["MX Routing & Vendor Identification (Proofpoint, Google Workspace)"]
    end
    subgraph Certificate_Transparency["Phase 3: Certificate Transparency & Passive Mapping"]
        Domain --> CrtSh["Certificate Transparency Logs (crt.sh API)"]
        Domain --> Subfinder["Subfinder & Amass Multi-Source Ingestion"]
        CrtSh --> SubdomainList["Discovered Subdomains (dev, staging, vpn, api)"]
        Subfinder --> SubdomainList
    end
    subgraph Attack_Surface_Synthesis["Phase 4: Attack Surface Dossier"]
        SubdomainList --> LiveProbe["HTTPx / DNS Resolution (Live vs Dead Assets)"]
        LiveProbe --> AttackSurfaceDossier["Complete Enterprise Attack Surface Map"]
    end
```

---

## Technical Breakdown & Investigative Mechanics

### 1. Digging Deep: Authoritative DNS Parsing via CLI

Rather than relying on web portals, analysts utilize standard Unix DNS utilities like `dig`:

```bash
# Query all primary DNS record types simultaneously
dig target-corp.com ANY +noall +answer

# Query specific authoritative Name Servers (NS)
dig target-corp.com NS +short

# Query Mail Exchanger (MX) records
dig target-corp.com MX +short
```

#### Mining TXT Records for Third-Party Vendor Footprints:
The DNS TXT record is frequently abused to store domain ownership verification strings:

```bash
dig target-corp.com TXT +short
```

#### Sample Real-World TXT Output:
```text
"v=spf1 include:_spf.google.com include:servers.mcsv.net include:mailgun.org ip4:198.51.100.0/24 -all"
"google-site-verification=rX9kL2z8Jq7..."
"atlassian-domain-verification=3kL9p0z..."
"docusign=059a42e1..."
"adobe-id-verification=189a71b..."
```
* **Intelligence Gained**: The target utilizes **Google Workspace** for corporate email, **Mailchimp** and **Mailgun** for marketing, **Atlassian Cloud** (Jira/Confluence), **DocuSign** for legal contracts, and **Adobe Creative Cloud**.

---

### 2. Mining Certificate Transparency Logs via `crt.sh`

Certificate Transparency (CT) is an open framework designed to detect misissued SSL certificates. Every time an enterprise requests an SSL certificate (even for an internal staging or testing server), it is permanently logged to public CT ledgers.

```bash
#!/usr/bin/env bash
# crtsh_subdomain_miner.sh - Automated Subdomain Extraction from CT Logs
TARGET_DOMAIN="target-corp.com"
echo "[*] Querying crt.sh for %.$TARGET_DOMAIN..."

curl -s "https://crt.sh/?q=%25.${TARGET_DOMAIN}&output=json" \
    | jq -r '.[].name_value' \
    | sed 's/\*\.//g' \
    | sort -u > "ct_subdomains_${TARGET_DOMAIN}.txt"

echo "[+] Discovered $(wc -l < "ct_subdomains_${TARGET_DOMAIN}.txt") unique subdomains."
head -n 10 "ct_subdomains_${TARGET_DOMAIN}.txt"
```

#### High-Value Subdomains Frequently Discovered via CT Logs:
* `vpn.target-corp.com` (Exposed SSL-VPN gateways: Fortinet, Pulse Secure, Cisco AnyConnect)
* `jenkins-staging.target-corp.com` (Unauthenticated CI/CD build pipelines)
* `grafana.target-corp.com` (Internal metric dashboards)
* `dev-api-v2.target-corp.com` (Staging API endpoints with weak authentication)

---

### 3. Automated Subdomain Reconnaissance Pipeline

Modern offensive security teams combine multiple passive data sources into a unified pipeline using ProjectDiscovery's **Subfinder** and **HTTPx**:

```bash
# Step 1: Execute passive subdomain discovery across 30+ free API sources
subfinder -d target-corp.com -silent -all -o subdomains_raw.txt

# Step 2: Probe discovered subdomains for active HTTP/HTTPS web servers
httpx -l subdomains_raw.txt \
      -silent \
      -status-code \
      -title \
      -tech-detect \
      -follow-redirects \
      -o live_web_assets.txt
```

#### Output Analysis:
```text
https://vpn.target-corp.com [200] [Pulse Connect Secure SSL VPN] [Pulse Secure]
https://wiki.target-corp.com [200] [Confluence - Acme Corp] [Atlassian Confluence, Java]
https://api.target-corp.com [401] [Unauthorized API Gateway] [Nginx, Express]
https://test.target-corp.com [403] [403 Forbidden] [Apache 2.4.41]
```

---

### 4. Testing for DNS Zone Transfers (`AXFR`)

A DNS Zone Transfer (`AXFR`) is a mechanism intended to replicate DNS databases between primary and secondary nameservers. If misconfigured, an unauthenticated external user can download the entire DNS zone file in a single query:

```bash
# Identify authoritative nameservers
NAMESERVERS=$(dig target-corp.com NS +short)

# Attempt zone transfer against each nameserver
for ns in $NAMESERVERS; do
    echo "[*] Testing Zone Transfer against: $ns"
    dig axfr @$ns target-corp.com
done
```
* If the server responds with a complete dump of internal hostnames and IP addresses, the domain suffers from a critical DNS misconfiguration.

---

## Real-World Case Scenario

> **Case Study: Red Team Perimeter Infiltration via Orphaned Subdomain**
>
> During an external adversary emulation engagement against an international retailer, the client's primary web application (`www.client-retail.com`) was protected by a strict Cloudflare enterprise WAF.
>
> The red team initiated domain reconnaissance:
> 1. Querying **`crt.sh`** revealed a certificate issued three weeks prior for: `dev-payments-gateway.client-retail.com`.
> 2. Resolving the IP address of this subdomain showed it pointed directly to an unshielded AWS Elastic IP address, bypassing Cloudflare completely.
> 3. Visiting the subdomain presented an unfinished developer payment portal with default Django debug mode enabled (`DEBUG = True`).
> 4. Triggering a synthetic HTTP error revealed the server's internal environment variables, including AWS access keys and database credentials, resulting in full perimeter breach.

---

## Defensive Countermeasures & OpSec Recommendations

For network architects, DNS administrators, and corporate security teams:

1. **Disable Unrestricted DNS Zone Transfers**: Ensure all authoritative nameservers explicitly deny `AXFR` queries from unauthorized IP addresses (`allow-transfer { none; };` in BIND).
2. **Monitor Certificate Transparency Logs**: Deploy automated monitoring (via *Certstream* or *Cloudflare CT Monitoring*) to receive real-time alerts whenever a new SSL certificate is issued for your enterprise domain.
3. **Decommission Orphaned DNS Records**: Regularly audit DNS CNAME records pointing to external SaaS providers (AWS S3, GitHub Pages, Zendesk) to prevent **Subdomain Takeover** attacks.

---

## Conclusion & Next Steps

Chapter 16 proves that domain reconnaissance is the bedrock of attack surface management. By leveraging authoritative DNS queries, historical WHOIS archives, and Certificate Transparency log mining, an investigator can map an enterprise footprint comprehensively.

In **Chapter 17: IP Addresses & Networks**, we advance from domain names to raw network infrastructure: BGP routing tables, ASN mapping, passive Shodan scanning, and SSL JARM/JA3 fingerprinting.
"""

# Chapter 17
ch17 = """---
mermaid: true
title: "OSINT Techniques: Chapter 17 - IP Addresses & Networks"
date: 2026-11-18 13:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, ip-addresses, networks, bgp, asn, shodan, censys, jarm, ja3, threat-intel, michael-bazzell]
description: "An exhaustive breakdown of Chapter 17 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing IP address reconnaissance, BGP routing tables, ASN allocations, Shodan banner queries, and cryptographic JARM fingerprinting."
image:
  path: /assets/images/posts/osint/chapter-17-cover.png
  alt: "OSINT Techniques Chapter 17 Summary - IP Addresses & Networks"
series: "Open Source Intelligence Techniques"
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our seventeenth chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by **Michael Bazzell**.

While domain names provide human-readable labels, the internet operates strictly on **IP addresses and Autonomous Systems (ASNs).** Every network packet routed across the global backbone traverses routers governed by the Border Gateway Protocol (BGP). To the cyber intelligence analyst, network engineer, or offensive security researcher, an IP address is an immutable anchor linking a server to its hosting provider, geographic data center, operating network owner, and adjacent exposed services.

In **Chapter 17: IP Addresses & Networks**, Bazzell navigates the technical core of internet routing. An investigator does not merely run a simple ping; they **interrogate BGP routing tables, map Autonomous System Numbers (ASNs), harvest internet-wide scan banners via Shodan and Censys, and pivot across cryptographic TLS fingerprints (JARM, JA3/JA4).** In this comprehensive guide, we dissect network intelligence tradecraft.

---

## Key Takeaways

* **The Architecture of Autonomous Systems (ASNs)**: The global internet is not a single unified web; it is an aggregation of over 100,000 independent networks called Autonomous Systems (ASNs). Knowing a target's ASN exposes their entire allocated IP CIDR block ranges.
* **BGP Routing as Ground Truth**: Querying BGP routing tables reveals which internet service providers announce routes for a target's IP prefix, uncovering upstream transit providers and multi-homed failover links.
* **Passive Internet Scanners (Shodan & Censys)**: Rather than scanning a target's IP directly (which triggers intrusion detection systems), investigators query passive scanning engines that scan the entire IPv4 address space continuously, retrieving open ports, software banners, and SSL certificates out-of-band.
* **Cryptographic JARM Fingerprinting**: JARM is an active TLS server fingerprinting tool developed by Salesforce. By sending 10 crafted TLS Client Hello packets and hashing the server's responses, JARM generates a unique 62-character hexadecimal fingerprint that identifies specific Cobalt Strike command-and-control (C2) servers, Metasploit listeners, or custom malware backends.

---

## Architectural & Investigative Workflow

The following flowchart outlines the network infrastructure reconnaissance and fingerprinting lifecycle:

```mermaid
flowchart TD
    subgraph IP_Discovery["Phase 1: Seed IP & ASN Resolution"]
        DomainOrIP["Target Domain or IP Address"] --> DNS["Resolve Public A / AAAA Records"]
        DNS --> ASN["Query BGP Routing Table & ASN Allocation (Hurricane Electric BGP)"]
        ASN --> CIDR["Identify Complete Corporate IP Range (e.g., 198.51.100.0/24)"]
    end
    subgraph Passive_Scanning["Phase 2: Passive Internet Scan Harvesting"]
        CIDR --> Shodan["Query Shodan API (net:198.51.100.0/24)"]
        CIDR --> Censys["Query Censys Search Engine (services.banner:*)"]
        Shodan --> PortAudit["Exposed Services, Open Ports, Software Banners"]
        Censys --> PortAudit
    end
    subgraph Cryptographic_Fingerprinting["Phase 3: TLS & Protocol Fingerprinting"]
        PortAudit --> JARM["Execute JARM Fingerprint Probe on Discovered TLS Ports"]
        JARM --> C2Pivot["Pivot on Unique JARM Hashes to Find Undisclosed C2 Nodes"]
    end
    subgraph Attribution_Synthesis["Phase 4: Network Infrastructure Dossier"]
        PortAudit --> NetworkDossier["Complete Network Attack Surface & Threat Attribution"]
        C2Pivot --> NetworkDossier
    end
```

---

## Technical Breakdown & Investigative Mechanics

### 1. BGP Routing & Autonomous System Number (ASN) Interrogation

Every enterprise of significant scale operates its own Autonomous System Number (ASN) assigned by regional internet registries (ARIN, RIPE, APNIC):

```bash
# Step 1: Identify the ASN governing a target IP address using whois
whois -h whois.cymru.com "198.51.100.25"

# Sample Output:
# AS      | IP               | AS Name
# 13335   | 198.51.100.25    | CLOUDFLARENET, US
```

#### Querying Hurricane Electric BGP Toolkit (`bgp.he.net`):
Navigating to `https://bgp.he.net/AS13335` reveals:
* **Prefixes Originated**: Every IPv4 and IPv6 block routed by this organization.
* **BGP Peers & Upstream Providers**: The transit networks carrying traffic for this entity.
* **IXP Presence**: Internet Exchange Points where the network physically peers with other carriers.

---

### 2. Passive Internet-Wide Reconnaissance via Shodan CLI

The **Shodan** command-line interface allows automated querying of exposed internet infrastructure without interacting directly with the target:

```bash
# Initialize Shodan CLI with your API key
shodan init YOUR_SHODAN_API_KEY

# Query all exposed assets inside a target corporate CIDR block
shodan search "net:198.51.100.0/24" --fields ip_str,port,org,hostnames

# Search for specific exposed administrative interfaces belonging to an organization
shodan search "org:'Target Corporation' product:'Apache httpd' port:8080"
```

#### High-Value Shodan Search Filters for Investigators:
* `net:"x.x.x.x/24"`: Restricts results to an exact subnet.
* `ssl.cert.subject.CN:"target-corp.com"`: Discovers all IP addresses hosting an SSL certificate for the target domain (bypassing CDN/WAF proxies).
* `vuln:"CVE-2023-34362"`: Identifies servers vulnerable to specific unpatched vulnerabilities within a corporate IP range.
* `has_screenshot:true`: Surfaces open VNC, RDP, and industrial SCADA interfaces with visual desktop captures.

---

### 3. Cryptographic JARM Server Fingerprinting

**JARM** generates a 62-character hash representing how a server's TLS stack negotiates cryptographic ciphers:

```bash
# Clone and execute the JARM scanner
git clone https://github.com/salesforce/jarm.git
cd jarm
python3 jarm.py 198.51.100.25 -p 443
```

#### Sample JARM Hash:
```text
29d29d00029d29d21c41d41d00041d446101c0c00000000000000000000000
```

#### Why JARM is a Threat Hunter's Secret Weapon:
1. **Malware C2 Tracking**: Standard installations of *Cobalt Strike*, *Mythic*, or *Sliver* command-and-control frameworks running on default Kali Linux configurations produce identical, highly specific JARM hashes.
2. **Pivoting to Undisclosed Infrastructure**: Once a threat actor's C2 JARM hash is identified, querying Shodan for:
   ```text
   ssl.jarm:29d29d00029d29d21c41d41d00041d446101c0c00000000000000000000000
   ```
   Instantly reveals **all other C2 servers** deployed by the same threat actor globally, regardless of domain name or hosting provider.

---

### 4. Bypassing Cloudflare & Reverse Proxies to Find Origin IPs

Adversaries and enterprises place reverse proxy CDNs (such as Cloudflare or Akamai) in front of web servers to mask the true origin IP address.

```mermaid
graph LR
    User["Public Internet Traffic"] --> WAF["Cloudflare Reverse Proxy (Masks Real IP)"]
    WAF --> Origin["Real Backend Origin Web Server (Exposed on Unprotected IP)"]
```

#### Methodologies to Locate the True Origin IP:
1. **Historical DNS A-Record Lookups**: Check historical DNS databases (SecurityTrails, ViewDNS.info) for the IP address the domain pointed to *before* Cloudflare was deployed.
2. **SSL Certificate Serial Number Pivoting**:
   * Inspect the target's current SSL certificate serial number.
   * Query Censys for that exact certificate serial:
     ```text
     services.tls.certificates.leaf_data.serial_number: "1234567890ABCDEF"
     ```
   * Censys returns every public IP hosting that certificate, frequently revealing the real origin server listening on port 443 with direct access.

---

## Real-World Case Scenario

> **Case Study: Unmasking a Ransomware Operation's Master C2 Server**
>
> A ransomware group was encrypting healthcare networks, leaving ransom notes directing victims to an anonymized Tor `.onion` negotiation portal.
>
> Threat intelligence analysts engaged in active network tracking:
> 1. An incident responder recovered a compiled malware sample from an infected workstation.
> 2. Static analysis revealed a hardcoded fallback IP address: `203.0.113.88:8443`.
> 3. Running **JARM** against `203.0.113.88:8443` generated a unique signature: `2ad2ad16d2ad2ad22c2ad2ad2ad2ad...`.
> 4. Querying Shodan for that exact JARM hash returned 14 other IP addresses across three bulletproof hosting providers in Eastern Europe.
> 5. One of the servers had an open SSH port displaying an internal banner: `OpenSSH_8.2p1 Ubuntu-4ubuntu0.5-internal-dev-vault`.
> 6. Law enforcement issued a preservation request to the upstream hosting provider, seizing the master decryptor database and releasing the decryption keys to victims for free.

---

## Defensive Countermeasures & OpSec Recommendations

For cloud architects, network administrators, and enterprise defenders:

1. **Enforce Strict Egress and Ingress Firewall Whitelisting on Origin Servers**: Configure origin web servers to accept incoming HTTP/HTTPS traffic strictly from Cloudflare's published IP ranges, dropping all direct internet connections.
2. **Sanitize Outbound Email Headers**: Ensure internal application servers sending automated customer emails (e.g., password resets) do not leak origin internal IP addresses in the `Received:` headers.
3. **Randomize TLS Handshake Configurations to Obfuscate JARM**: Configure web servers with non-standard cipher order preference to alter the default JARM signature, preventing automated adversary clustering.

---

## Conclusion & Next Steps

Chapter 17 demonstrates that IP addresses, BGP routing, and cryptographic TLS handshakes reveal the physical and logical realities of internet infrastructure. By combining BGP table analysis, passive Shodan scanning, and JARM fingerprinting, an investigator can track infrastructure across the globe.

In **Chapter 18: Government & Corporate Records**, we pivot from network infrastructure to corporate legal entities: OpenCorporates APIs, SEC EDGAR 10-K mining, and global maritime shipping bills of lading.
"""

# Chapter 18
ch18 = """---
mermaid: true
title: "OSINT Techniques: Chapter 18 - Government & Corporate Records"
date: 2026-11-18 14:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, corporate-records, opencorporates, sec-edgar, importyeti, pacer, supply-chain, compliance, michael-bazzell]
description: "An exhaustive breakdown of Chapter 18 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing corporate entity registries, SEC EDGAR filings, international maritime bills of lading, and court docket mining."
image:
  path: /assets/images/posts/osint/chapter-18-cover.png
  alt: "OSINT Techniques Chapter 18 Summary - Government & Corporate Records"
series: "Open Source Intelligence Techniques"
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our eighteenth chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by **Michael Bazzell**.

When tracking organized cybercrime syndicates, financial fraudsters, sanctioned state actors, or corporate espionage networks, investigations invariably intersect with the legal mechanisms of capitalism: **registered corporate entities, offshore shell holding companies, public regulatory filings, and international maritime trade manifests.**

In **Chapter 18: Government & Corporate Records**, Bazzell establishes the methodology for corporate intelligence. Modern organizations cannot operate in complete secrecy; to open bank accounts, acquire property, import physical goods, or sue competitors, they must file paperwork with government registries. In this comprehensive guide, we dissect the OpenCorporates global database, mine US Securities and Exchange Commission (SEC) EDGAR regulatory filings, analyze maritime shipping bills of lading via ImportYeti, and query federal court dockets.

---

## Key Takeaways

* **The Shell Company Vulnerability**: While jurisdictions like Delaware, Wyoming, Nevada, and the Cayman Islands allow anonymous corporate formations, corporations must maintain a registered legal agent, file annual reports, and list beneficial officers or authorized signatories.
* **OpenCorporates as the Global Aggregator**: *OpenCorporates* indexes over 200 million companies across 140 jurisdictions, providing a unified search engine for tracing corporate directors across multiple international holdings.
* **SEC EDGAR Regulatory Goldmine**: Publicly traded US corporations must disclose extensive operational details in SEC filings: Form 10-K (annual reports), Form 10-Q (quarterly reports), Form 8-K (material events and cybersecurity incidents), and Form 4 (insider stock transactions).
* **Maritime Shipping Manifests (Bills of Lading)**: International ocean freight imports are public records under US Customs regulations. Databases like *ImportYeti* and *Panjiva* map an organization's complete manufacturing supply chain, vendor relationships, and shipping frequency.
* **Judicial Court Dockets (PACER & CourtListener)**: Federal civil, criminal, and bankruptcy filings contain unredacted exhibits, contractual agreements, deposition transcripts, and law enforcement search warrant affidavits.

---

## Architectural & Investigative Workflow

The following flowchart outlines the corporate and regulatory intelligence aggregation pipeline:

```mermaid
flowchart TD
    subgraph Corporate_Entity_Mapping["Phase 1: Legal Entity & Officer Discovery"]
        TargetCompany["Target Enterprise / Shell Company Name"] --> OpenCorp["OpenCorporates Global Registry Search"]
        OpenCorp --> Filings["Articles of Incorporation & Registered Agent Records"]
        Filings --> Officers["Extract Officer, Director & Shareholder Names"]
    end
    subgraph Regulatory_Financial_Mining["Phase 2: Regulatory & Financial Disclosures"]
        TargetCompany --> EDGAR["SEC EDGAR System (Form 10-K, 8-K, Form 4)"]
        EDGAR --> Subsidiaries["Exhibit 21: Full List of Subsidiaries & Offshore Holdings"]
        EDGAR --> Executives["Executive Compensation, Stock Sales & Legal Proceedings"]
    end
    subgraph Supply_Chain_Maritime["Phase 3: Maritime Trade & Bills of Lading"]
        TargetCompany --> ImportYeti["ImportYeti / Panjiva US Customs Manifests"]
        ImportYeti --> OverseasSuppliers["Identify Foreign Suppliers, Freight Ports, Product Weights"]
    end
    subgraph Judicial_Records["Phase 4: Litigation & Court Forensics"]
        Officers --> CourtListener["CourtListener / PACER Federal & State Dockets"]
        CourtListener --> Depositions["Evidentiary Exhibits, Contracts, Settlement Terms"]
        Officers --> UnifiedDossier["Comprehensive Corporate & Executive Dossier"]
        Subsidiaries --> UnifiedDossier
        OverseasSuppliers --> UnifiedDossier
        Depositions --> UnifiedDossier
    end
```

---

## Technical Breakdown & Investigative Mechanics

### 1. Global Entity Reconnaissance via OpenCorporates API

OpenCorporates provides a programmatic REST API to query registered corporate entities and officers worldwide:

```bash
# Querying OpenCorporates for a target enterprise entity via curl
curl -s "https://api.opencorporates.com/v0.4/companies/search?q=Target+Holdings&format=json" \
    | jq '.results.companies[] | {
        name: .company.name,
        jurisdiction: .company.jurisdiction_code,
        incorporation_date: .company.incorporation_date,
        status: .company.current_status,
        registry_url: .company.opencorporates_url
    }'
```

#### What Corporate Filings Reveal:
* **Date of Formation**: Verifies if an entity is a legitimate operating business or an ephemeral shell created two weeks before a suspicious transaction.
* **Registered Agent**: Identifies legal representation (e.g., Corporation Service Company, CT Corporation) or unmasks a personal attorney's office address.
* **Associated Directors**: Discovering that the same individual serves as director for 50 unrelated companies indicates a professional nominee director used to obscure true beneficial ownership.

---

### 2. Mining SEC EDGAR Filings for Threat Intelligence

The US Securities and Exchange Commission (SEC) maintains **EDGAR**, an electronic database of all filings submitted by public companies:

```text
# High-Value SEC EDGAR Forms:
# 10-K: Annual comprehensive business review.
# 10-Q: Quarterly unaudited financial statement.
# 8-K:  Current report of unscheduled material events (e.g., ransomware breaches).
# Form 4: Insider stock acquisitions and sales by executive directors.
# DEF 14A: Proxy statements detailing board relationships and beneficial ownership.
```

#### Finding Corporate Subsidiaries via Exhibit 21:
Every annual **Form 10-K** filing includes **Exhibit 21 (Subsidiaries of the Registrant)**, which provides an exhaustive, legally verified list of every global subsidiary, operating company, and regional entity owned by the parent corporation:

```text
Search Query on SEC EDGAR:
"Acme Corporation" "Exhibit 21" OR "List of Subsidiaries"
```
* **Red Team Utility**: Maps forgotten international subsidiaries operating independent, unmonitored IT networks and domain infrastructure.

---

### 3. Supply Chain Forensics via Maritime Bills of Lading (ImportYeti)

Under the US Freedom of Information Act and Customs regulations, every ocean freight container entering a US port generates a **Bill of Lading (BOL)**:

```mermaid
graph LR
    Supplier["Foreign Supplier Factory (e.g., Shenzhen Electronics Co.)"] --> Vessel["Container Vessel Manifest"]
    Vessel --> USPort["US Port of Entry (Long Beach / Newark)"]
    USPort --> BOL["US Customs Bill of Lading (Public Manifest)"]
    BOL --> ImportYeti["ImportYeti / Panjiva Searchable Record"]
    ImportYeti --> Analyst["Analyst Maps Vendor, Volume, HS Codes, Frequency"]
```

#### Critical Data Points Extracted from Bills of Lading:
1. **True Manufacturing Partners**: Bypasses corporate marketing claims to expose the exact foreign factories producing a company's hardware.
2. **Harmonized System (HS) Codes**: Classifies the precise materials or technology being shipped (e.g., encrypted hardware, specialized chemicals).
3. **Shipment Volume & Seasonality**: Detects product launch timelines months before public press releases by tracking spikes in ocean freight container arrivals.

---

### 4. Mining Judicial Dockets via CourtListener & PACER

When companies or individuals face litigation, federal court filings provide unfiltered documentary evidence:

#### The RECAP Project & CourtListener:
While official PACER access costs $0.10 per page, the non-profit **Free Law Project** operates *CourtListener* and the *RECAP* browser extension, providing free public access to millions of federal court dockets:

* **Unredacted Contract Attachments**: Breach of contract lawsuits frequently attach full commercial agreements, source code licensing deals, and non-disclosure agreements as court exhibits.
* **Search Warrant Affidavits**: Criminal indictments often attach FBI or Homeland Security Investigations (HSI) search warrant affidavits detailing IP addresses, seized cryptocurrency wallets, and undercover informant communications.

---

## Real-World Case Scenario

> **Case Study: Uncovering Sanctioned Procurement Networks**
>
> An investigative journalism consortium suspected that an aerospace component manufacturer in Western Europe was illegally exporting dual-use guidance components to a sanctioned regime.
>
> An OSINT investigator executed a corporate intelligence sweep:
> 1. Querying **OpenCorporates** identified a newly incorporated intermediary trading firm in Dubai: *"Vanguard Logistics FZE"*.
> 2. The corporate registry listed a sole director with an address in Cyprus.
> 3. Running the company name through **ImportYeti** revealed 24 maritime container shipments arriving from an electronics supplier in Southeast Asia, with cargo descriptions matching drone telemetry transmitters.
> 4. Searching **CourtListener** for the director's name uncovered a 2019 civil bankruptcy proceeding in London where the director had declared ownership of three offshore shell companies registered in the British Virgin Islands.
> 5. The documentary trail linked the intermediary directly to a front company operated by the sanctioned military apparatus, leading to asset freezes by international regulators.

---

## Defensive Countermeasures & OpSec Recommendations

For corporate executives, high-net-worth founders, and compliance officers:

1. **Utilize Nominee Services & Statutory Trusts**: Structure private assets and operating businesses through statutory business trusts or professional corporate nominee directors to maintain privacy on public Secretary of State portals.
2. **Request Customs Confidentiality for Maritime Shipments**: Submit an official request to US Customs and Border Protection (CBP) under 19 CFR 103.31 requesting biennial confidentiality of your corporate name and address on vessel manifests.
3. **File Motions to Seal Sensitive Court Exhibits**: During litigation, ensure legal counsel proactively files protective orders and motions to seal proprietary technical exhibits and customer lists before they are entered into the public docket.

---

## Conclusion & Next Steps

Chapter 18 proves that regulatory compliance and legal filings create an immutable public paper trail. By leveraging OpenCorporates APIs, mining SEC EDGAR disclosures, and analyzing maritime bills of lading, an investigator can deconstruct complex corporate ownership structures.

In **Chapter 19: Custom Python Tools**, we transition into software automation: authoring asynchronous scrapers, implementing rate-limit jitter, and building proxy-rotated intelligence pipelines.
"""

write_post("2026-11-18-osint-techniques-chapter-13.md", ch13)
write_post("2026-11-18-osint-techniques-chapter-14.md", ch14)
write_post("2026-11-18-osint-techniques-chapter-15.md", ch15)
write_post("2026-11-18-osint-techniques-chapter-16.md", ch16)
write_post("2026-11-18-osint-techniques-chapter-17.md", ch17)
write_post("2026-11-18-osint-techniques-chapter-18.md", ch18)

print("Batch 13 to 18 generated successfully!")
