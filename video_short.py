import os
import math
from moviepy.editor import VideoFileClip, concatenate_videoclips, clips_array

def process_videos(output_name="final_output_bottom_loop.mp4"):
    # Path ไฟล์ของคุณ
    video1_path = "/Users/tar/Desktop/sytiveX/Sytive drawing/result/Gemini_Generated_Image_1nub9x1nub9x1nub/Gemini_Generated_Image_1nub9x1nub9x1nub.mp4"
    video2_path = "/Users/tar/Desktop/sytiveX/Sytive drawing/books/book 1/A_seamless_lofistyle_202512132204.mp4"

    # 1. โหลดวิดีโอ
    clip_top = VideoFileClip(video1_path)    # วิดีโอ 1 (1:1) - ตัวหลักเรื่องเวลา
    clip_bottom = VideoFileClip(video2_path) # วิดีโอ 2 (16:9) - ตัวที่จะนำมาต่อ (Loop)

    # 2. ตั้งค่าเวลาเป้าหมาย (ยึดตามวิดีโอ 1 ด้านบน)
    target_duration = clip_top.duration
    bottom_clip_duration = clip_bottom.duration

    # 3. จัดการ Concat วิดีโอ 2 (ด้านล่าง) ให้ยาวเท่ากับวิดีโอ 1
    # คำนวณจำนวนรอบที่ต้องใช้ (ถ้า วิดีโอ 2 สั้นกว่า วิดีโอ 1)
    if bottom_clip_duration < target_duration:
        repeat_count = math.ceil(target_duration / bottom_clip_duration)
        print(f"กำลังวนลูปวิดีโอด้านล่าง (วิดีโอ 2) จำนวน {repeat_count} รอบ...")
        
        clips_to_concat = [clip_bottom] * repeat_count
        clip_bottom_repeated = concatenate_videoclips(clips_to_concat)
        clip_bottom_final = clip_bottom_repeated.subclip(0, target_duration)
    else:
        # ถ้าวิดีโอ 2 ยาวกว่าอยู่แล้ว ให้ตัดให้เท่ากับวิดีโอ 1
        clip_bottom_final = clip_bottom.subclip(0, target_duration)

    # 4. ปรับขนาดความกว้าง (Resize) ให้เท่ากัน
    # ยึดความกว้างของวิดีโอ 1 (ด้านบน) เป็นหลัก เพื่อให้ Stack กันพอดี
    target_width = clip_top.w
    clip_bottom_resized = clip_bottom_final.resize(width=target_width)

    # 5. รวมวิดีโอ (ตำแหน่ง: 1 อยู่บน, 2 อยู่ล่าง)
    final_video = clips_array([[clip_top], [clip_bottom_resized]])
    
    # ล็อคเวลาสุดท้ายให้เป๊ะ
    final_video = final_video.set_duration(target_duration)

    # 6. Export ไฟล์
    final_video.write_videofile(
        output_name, 
        codec="libx264", 
        audio_codec="aac",
        fps=24,
        preset="ultrafast",
        remove_temp=True
    )

    # ปิดไฟล์เพื่อคืน Memory
    clip_top.close()
    clip_bottom.close()
    print(f"\n✅ เสร็จสมบูรณ์!")
    print(f"🎬 วิดีโอด้านล่าง (2) วนลูปจนจบเท่ากับวิดีโอด้านบน (1) เรียบร้อยแล้ว")

if __name__ == "__main__":
    process_videos()