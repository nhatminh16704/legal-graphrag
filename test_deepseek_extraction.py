import json
import sys
from openai import OpenAI

# Cấu hình UTF-8 cho console Windows
sys.stdout.reconfigure(encoding='utf-8')

# ========================================
# ĐỌC SYSTEM PROMPT TỪ FILE MD
# ========================================
def load_system_prompt(file_path="legal_extraction_prompt.md"):
    """Đọc nội dung system prompt từ file markdown"""
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    return content

# Khởi tạo client DeepSeek
client = OpenAI(
    api_key="sk-859d166573e346ec9ae58a5c9cd5691b", # Nhập API Key của bạn vào đây
    base_url="https://api.deepseek.com/v1"
)

# Load prompt từ file
SYSTEM_PROMPT = load_system_prompt("legal_extraction_prompt.md")

# ========================================
# DỮ LIỆU TEST
# ========================================
test_text = """
Điều 1. Phạm vi điều chỉnh (Luật Doanh nghiệp 2020, Số: 59/2020/QH14, ban hành ngày 17/06/2020)
1. Luật này quy định về thành lập, tổ chức quản lý và hoạt động của doanh nghiệp thuộc các thành phần kinh tế tại Việt Nam.
2. Doanh nghiệp là tổ chức có tên riêng, có tài sản, có trụ sở giao dịch ổn định, được thành lập hoặc đăng ký thành lập theo quy định của pháp luật.
"""

# ========================================
# GỌI DEEPSEEK API
# ========================================
def extract_entities_relations(text):
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Hãy trích xuất thông tin từ văn bản sau:\n\n{text}"}
        ],
        temperature=0.1,
        response_format={"type": "json_object"}
    )
    
    result = response.choices[0].message.content
    
    try:
        data = json.loads(result)
        return data
    except json.JSONDecodeError as e:
        print("Lỗi parse JSON:", e)
        print("Raw response:", result)
        return {"entities": [], "relations": []}

# ========================================
# CHẠY TEST
# ========================================
if __name__ == "__main__":
    print("="*60)
    print("📥 ĐANG TRÍCH XUẤT ENTITY & RELATION...")
    print(f"📄 System Prompt loaded from: legal_extraction_prompt.md")
    print("="*60)
    
    result = extract_entities_relations(test_text)
    
    print("\n✅ KẾT QUẢ TRÍCH XUẤT:")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    # Lưu ra file JSON
    output_file = "extracted_data.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"💾 Đã lưu kết quả vào file: {output_file}")
    
    print("\n" + "="*60)
    print(f"📊 Số Entity: {len(result.get('entities', []))}")
    print(f"🔗 Số Relation: {len(result.get('relations', []))}")
    print("="*60)
