# นักสืบ Software Failure

### **OpenAI – Hugging Face Incident**  
##### July 2026

## 1 เกิดอะไรขึ้น

รอเขียน

## 2 ผลกระทบ

- **ระบบที่ได้รับผลกระทบ** โครงสร้างพื้นฐานภายในของ Hugging Face ถูกบุกรุกโดย AI Agent ทำให้สามารถเข้าถึงระบบประมวลผลข้อมูลและระบบภายในบางส่วนได้
- **ข้อมูลที่ได้รับผลกระทบ** AI Agent สามารถเข้าถึงคำตอบของชุดทดสอบ ExploitGym จากฐานข้อมูลจริงของ Hugging Face ได้
- **บัญชีที่ได้รับผลกระทบ** พบว่ามีบัญชีผู้ใช้ 4 บัญชีบนบริการภายนอก 4 แห่งถูกเข้าถึงโดย AI Agent โดยบางบัญชีถูกใช้เป็นจุดส่งต่อข้อมูลและจัดเก็บข้อมูล

แหล่งอ้างอิง OpenAI (2026)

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

## แหล่งอ้างอิง

- OpenAI. (2026). OpenAI – Hugging Face Incident Technical Report. เผยแพร่วันที่ 27 สิงหาคม 2026  
https://cdn.openai.com/pdf/67869394-cb91-4c12-888c-5cbd85c7814c/OpenAI-Hugging-Face%20Incident-Technical-Report.pdf  
- OpenAI. (2026). OpenAI and Hugging Face partner to address security incident during model evaluation. เผยแพร่วันที่ 21 สิงหาคม 2026  
https://openai.com/th-TH/index/hugging-face-model-evaluation-security-incident/

## การใช้ AI

ใช้ cludeAI ช่วย ค้นหาบทความและรายงานจาก OpenAI โดยที่อ่านด้วยตนเองก่อนแล้วให้ AI แปลเป็นภาษาไทย รวมทั้งให้ช่วยอธิบาย CaaS, SSRF, และ RubyGems สุดท้ายให้ AI ลองสรุปจากที่อ่านมา ทุกบรรทัดในหัวข้อที่ 3 ตรวจสอบโดยการเทียบกับรายงานฉบับจริงแล้ว
