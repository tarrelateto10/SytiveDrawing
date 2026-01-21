from PIL import Image, ImageDraw, ImageFilter

img = Image.open("Gemini_Generated_Image_6719q16719q16719.png")
w, h = img.size

# สร้าง mask ดำทั้งภาพ
mask = Image.new("L", (w, h), 0)
draw = ImageDraw.Draw(mask)

# ตำแหน่งโลโก้ Gemini (ปรับจูนแล้วสำหรับภาพนี้)
x1 = w - 140
y1 = h - 140
x2 = w - 30
y2 = h - 30

# วาดพื้นที่ที่ต้องการให้ AI paint (สีขาว)
draw.ellipse((x1, y1, x2, y2), fill=255)

# เบลอขอบให้เนียน
mask = mask.filter(ImageFilter.GaussianBlur(6))
mask.save("gemini_mask.png")
