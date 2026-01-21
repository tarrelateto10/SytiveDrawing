import os
from moviepy.editor import VideoFileClip, concatenate_videoclips
import sys

TASK_FOLDER = sys.argv[1] if len(sys.argv) > 1 else r"/Users/tar/Desktop/sytiveX/Sytive drawing/result/all_videos" 

folder_path_input = TASK_FOLDER + '/final_drawing/all_videos' 
output_filename_input = TASK_FOLDER

def concatenate_videos_in_folder(folder_path, output_filename="combined_video.mp4", codec="libx264"):
    """
    รวมไฟล์วิดีโอทั้งหมด (.mp4, .avi, .mov) ที่อยู่ในโฟลเดอร์ที่กำหนด

    :param folder_path: Path ไปยังโฟลเดอร์ที่มีไฟล์วิดีโอ
    :param output_filename: ชื่อไฟล์วิดีโอที่ต่อเสร็จแล้ว
    :param codec: codec ที่ใช้ในการเข้ารหัสวิดีโอ (เช่น "libx264" สำหรับ .mp4)
    """

    if os.path.exists(output_filename):
        print(f"Skip existing Concet: {output_filename}")
        return

    # 1. กำหนดชนิดไฟล์วิดีโอที่ต้องการ
    video_extensions = ('.mp4', '.avi', '.mov', '.webm')

    # 2. ค้นหารายชื่อไฟล์วิดีโอทั้งหมดในโฟลเดอร์
    # และเรียงลำดับตามชื่อไฟล์ (ตรวจสอบให้แน่ใจว่าชื่อไฟล์เรียงตามลำดับที่คุณต้องการ)
    video_files = sorted([
        os.path.join(folder_path, f) 
        for f in os.listdir(folder_path) 
        if f.lower().endswith(video_extensions)
    ])

    if not video_files:
        print(f"❌ ไม่พบไฟล์วิดีโอในโฟลเดอร์: {folder_path}")
        return

    print(f"✅ พบไฟล์วิดีโอ {len(video_files)} ไฟล์: ")
    for f in video_files:
        print(f"- {os.path.basename(f)}")

    try:
        # 3. สร้าง VideoFileClip จากแต่ละไฟล์
        clips = [VideoFileClip(f) for f in video_files]

        # 4. รวมคลิปวิดีโอ
        # method="compose" ใช้สำหรับวิดีโอที่มีขนาดต่างกัน แต่ในกรณีนี้ใช้ได้เพราะขนาดเท่ากัน
        final_clip = concatenate_videoclips(clips)

        # 5. เขียนวิดีโอที่รวมแล้ว
        print(f"\n⏳ กำลังประมวลผลการรวมวิดีโอ... (อาจใช้เวลาหลายนาที)")
        final_clip.write_videofile(
            output_filename, 
            codec=codec, 
            audio_codec="aac", # โค้ดสำหรับเสียง
            temp_audiofile='temp-audio.m4a', # ไฟล์เสียงชั่วคราว
            remove_temp=True, # ลบไฟล์ชั่วคราวเมื่อเสร็จสิ้น
            verbose=False,
            logger=None # ปิดการแสดงผลที่ไม่จำเป็น
        )

        # 6. ปิดคลิปทั้งหมดเพื่อปล่อยหน่วยความจำ
        for clip in clips:
            clip.close()

        print(f"\n🎉 สำเร็จ! วิดีโอที่รวมแล้วถูกบันทึกที่: **{output_filename}**")

    except Exception as e:
        print(f"\n❌ เกิดข้อผิดพลาด: {e}")


# --- ส่วนของการเรียกใช้ ---
# **เปลี่ยน 'C:/Path/To/Your/Videos' เป็น path โฟลเดอร์จริงของคุณ**

concatenate_videos_in_folder(
    folder_path=folder_path_input,
    output_filename=f"{output_filename_input}/Combined_Final_Output.mp4"
)