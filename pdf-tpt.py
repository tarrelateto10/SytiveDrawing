import sys
import os
from pypdf import PdfReader, PdfWriter

def process_pdf(input_path):
    # กำหนดเลขหน้าที่ต้องการลบ (สามารถแก้ไขตรงนี้ได้)
    pages_to_delete = [1,2, 3, 4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58,60,62,64,66,68,70,72,74,76,78,80,82,84,86,88,90,92,94,96,98,100,102,104] 

    # ตรวจสอบว่าไฟล์มีอยู่จริงหรือไม่
    if not os.path.exists(input_path):
        print(f"Error: ไม่พบไฟล์ที่ระบุ: {input_path}")
        return

    try:
        # 1. เตรียมชื่อไฟล์ Output (เติม suffix '-tpt')
        # os.path.splitext จะแยกชื่อไฟล์กับนามสกุล (.pdf) ออกจากกัน
        root, ext = os.path.splitext(input_path)
        output_path = f"{root}-tpt{ext}"

        # 2. เริ่มกระบวนการลบหน้า
        reader = PdfReader(input_path)
        writer = PdfWriter()

        # แปลงเลขหน้าเป็น index (ลบ 1)
        pages_to_delete_index = [p - 1 for p in pages_to_delete]

        # วนลูปคัดลอกหน้า
        for i, page in enumerate(reader.pages):
            if i not in pages_to_delete_index:
                writer.add_page(page)

        # 3. บันทึกไฟล์
        with open(output_path, "wb") as f:
            writer.write(f)

        print(f"--- สำเร็จ ---")
        print(f"ไฟล์ต้นฉบับ: {input_path}")
        print(f"บันทึกไฟล์ใหม่ที่: {output_path}")

    except Exception as e:
        print(f"เกิดข้อผิดพลาด: {e}")

if __name__ == "__main__":
    # ตรวจสอบว่ามีการใส่ Argument มาหรือไม่
    if len(sys.argv) < 2:
        print("Usage: python remove_pages.py <path_to_pdf>")
    else:
        # sys.argv[1] คือ path ของไฟล์ที่พิมพ์ตามหลังคำสั่ง python
        # ใช้ ' '.join เพื่อรองรับกรณี path มีเว้นวรรคและ user ลืมใส่ quote (แต่แนะนำให้ใส่ quote ดีที่สุด)
        input_file_path = sys.argv[1]
        process_pdf(input_file_path)
