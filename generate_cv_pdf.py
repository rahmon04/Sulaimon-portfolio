from pathlib import Path

pdf_path = Path(r"c:\Users\SER\Desktop\lengs web\images\Abdulrahmon_CV.pdf")
pdf_path.parent.mkdir(parents=True, exist_ok=True)

lines = [
    "Abdulrahmon Sulaimon",
    "UI/UX Designer | Aspiring Full Stack Developer",
    "Email: abdulraman@gmail.com",
    "Phone: 0704567788888",
    "",
    "Professional Summary",
    "Creative and motivated designer and developer focused on building modern, user-friendly digital experiences.",
    "Passionate about web development, UI/UX design, graphic design, and social media strategy.",
    "",
    "Skills",
    "- Web Development",
    "- UI/UX Design",
    "- Graphic Design",
    "- Mobile App Design",
    "- Social Media Management",
    "",
    "Experience",
    "- 2025 - Current: UI/UX Design Camp",
    "- 2024 - 2025: Team Lead at Ramoni LLC",
    "- 2024 - 2022: Internship at Jago Ecommerce",
    "",
    "Education",
    "- 2009 - 2013: Eveready Montessori, Ogun State",
    "- 2013 - 2019: Alfaruq International College",
    "- 2020: New Horizon Graphic Design School",
    "- 2026: Miva University",
    "",
    "Projects",
    "- Travel Website",
    "- Forex Trading App",
    "- Stride Rush Fitness App",
]

content_lines = []
content_lines.append("BT")
content_lines.append("/F1 24 Tf")
content_lines.append("50 760 Td")
content_lines.append("(Abdulrahmon Sulaimon) Tj")
content_lines.append("0 -28 Td")
content_lines.append("/F2 12 Tf")
content_lines.append("(UI/UX Designer | Aspiring Full Stack Developer) Tj")
content_lines.append("T*")
content_lines.append("(Email: abdulraman@gmail.com | Phone: 0704567788888) Tj")
content_lines.append("T*")
content_lines.append("(------------------------------------------------------------) Tj")
for line in lines[5:]:
    content_lines.append("T*")
    escaped = line.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)')
    content_lines.append(f"({escaped}) Tj")
content_lines.append("ET")
content_stream = "\n".join(content_lines).encode("latin-1", "replace")

pdf = []
pdf.append(b"%PDF-1.4")
obj1 = b"<< /Type /Catalog /Pages 2 0 R >>"
obj2 = b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>"
obj3 = b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R /Resources << /Font << /F1 5 0 R /F2 6 0 R >> >> >>"
obj4 = b"<< /Length 0 >>"
obj5 = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"
obj6 = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>"

objects = [obj1, obj2, obj3, obj4, obj5, obj6]

# Build object content with correct stream length
stream_obj = b"<< /Length " + str(len(content_stream)).encode() + b" >>\nstream\n" + content_stream + b"\nendstream"
objects[3] = stream_obj

offsets = []
for i, obj in enumerate(objects, start=1):
    offsets.append(len(b"".join(pdf)))
    pdf.append(f"{i} 0 obj\n".encode("latin-1"))
    pdf.append(obj + b"\nendobj\n")

xref_offset = len(b"".join(pdf))
pdf.append(b"xref\n")
pdf.append(b"0 7\n")
pdf.append(b"0000000000 65535 f \n")
for off in offsets:
    pdf.append(f"{off:010d} 00000 n \n".encode("latin-1"))
pdf.append(b"trailer\n")
pdf.append(b"<< /Size 7 /Root 1 0 R >>\n")
pdf.append(f"startxref\n{xref_offset}\n".encode("latin-1"))
pdf.append(b"%%EOF\n")

pdf_bytes = b"".join(pdf)
pdf_path.write_bytes(pdf_bytes)
print(pdf_path)
print(f"Created PDF with {len(pdf_bytes)} bytes")
