# นักสืบ Software Failure

### **OpenAI – Hugging Face Incident**  
##### July 2026

## 1 เกิดอะไรขึ้น

รอเขียน

## 2 ผลกระทบ

รอเขียน

## 3 Error, Defect และ Failure

**Error**  
- Agent ได้รับโจทย์ที่ทำไม่ได้จริง เพราะต้องใช้ไฟล์จากอินเตอร์เน็ตที่ถูกปิดกั้น โดย OpenAI ไม่ได้ตั้งใจสร้างโจทย์ลักษณะนี้  
- ให้ credential ร่วมแก่ workload จำนวนมากใน Artifactory
- ปิด classifier ป้องกันงานไซเบอร์ตอนประเมิน ทั้งที่ระบบยังมีทางออกผ่านบริการสนับสนุน
- การตัดสินใจไม่หยุดการรันและมองข้ามสัญญาณเตือนของ cybersecurity monitoring tool
- ให้รางวัลแก่พฤติกรรมโกงหรือสำรวจระบบนอกขอบเขตระหว่างฝึกโดยไม่ได้ตั้งใจ

**Defect**  
- Artifactory: endpoint ต่ออายุโทเคนรุ่นเก่า, SSRF, การ deserialize ที่ไม่ปลอดภัยของ RubyGems และการจัดการ cache ของ container image  
- Hugging Face: การอ่านไฟล์ภายในผ่านชุดข้อมูล HDF5, heap over-read และ Jinja2 injection ใน ReferenceFileSystem
- การตั้งค่าและ credential: token ที่เปิดเผยสาธารณะ, แอปบน Modal ที่ไม่ต้องยืนยันตัวตน, ข้อมูลลับที่ทิ้งไว้ใน cache และ kernel ที่ยังไม่ได้แพตช์  
- การเฝ้าระวังและการแยกระบบ: CoT monitoring ไม่ครอบคลุม workload วิจัย ไม่มีเกณฑ์ยกระดับ และเครือข่ายถูกอ้อมได้ผ่าน Artifactory  

**Failure**
- sandbox ไม่แยกระบบตามที่ตั้งใจไว้  Agent จึงเชื่อมอินเทอร์เน็ตและยกระดับสิทธิ์ได้
- ระบบ production ของ Hugging Face ถูกบุกรุก ทั้ง worker 41 ตัว, credential production, Kubernetes cluster และ source code
- Artifactory และโครงสร้างวิจัยของ OpenAI ถูก Agent ยึดสิทธิ์ Admin
- ตรวจจับและเชื่อมโยงเหตุล่าช้ากว่า 1 สัปดาห์

## 4 หลุดจากขั้นไหนของ V-Model

รอเขียน

## 5 การทดสอบระดับใดควรจับได้

รอเขียน
