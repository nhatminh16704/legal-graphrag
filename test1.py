from FlagEmbedding import BGEM3FlagModel
import sys
import numpy as np

# Cấu hình UTF-8 cho console Windows
sys.stdout.reconfigure(encoding='utf-8')
# Khởi tạo model (use_fp16=True giúp chạy nhanh hơn nếu có GPU)
model = BGEM3FlagModel('BAAI/bge-m3', use_fp16=True)

# Dữ liệu mô phỏng cho Graph RAG
entities = [
    "Type: Company. Tên: Công ty TNHH Pin X. Công ty hàng đầu Việt Nam trong lĩnh vực sản xuất pin xe điện, hợp tác với các tập đoàn Nhật Bản. Ngành: Công nghệ cao, Quốc gia: Việt Nam",
    "Type: Company. Tên: Công ty CP Pin Y. Chuyên sản xuất pin xe máy điện và thiết bị lưu trữ năng lượng gia đình. Ngành: Sản xuất, Quốc gia: Việt Nam",
    "Type: Fruit. Tên: Táo Đỏ. Loại trái cây nhập khẩu từ New Zealand, có vị ngọt và giòn. Màu sắc: Đỏ",
    "Type: Person. Tên: Nguyễn Văn A. Giám đốc kỹ thuật của Công ty Pin X, chuyên gia về công nghệ pin Lithium. Quốc gia: Việt Nam"
]

# Embed các entity
entity_embeddings = model.encode(entities)['dense_vecs']

# Câu hỏi test (Query)
queries = [
    "Công ty pin X",           # Query ngắn
    "Ai là giám đốc kỹ thuật?", # Query suy luận
    "Trái cây New Zealand"      # Query không liên quan
]

# Embed các câu hỏi
query_embeddings = model.encode(queries)['dense_vecs']

# Hàm tính Cosine Similarity
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Test từng query
for i, query in enumerate(queries):
    print(f"\n{'='*50}")
    print(f"Query: \"{query}\"")
    print(f"{'='*50}")
    for j, entity in enumerate(entities):
        sim = cosine_similarity(query_embeddings[i], entity_embeddings[j])
        # Lấy tên entity để hiển thị (cắt phần đầu)
        name = entity.split("Tên: ")[1].split(".")[0] if "Tên: " in entity else entity[:30]
        print(f"  Similarity với [{name}]: {sim:.4f}")