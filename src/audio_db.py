import librosa
import numpy as np
from sklearn.neighbors import NearestNeighbors
import os

class AudioDatabaseSystem:
    def __init__(self):
        # Cấu trúc dữ liệu mở rộng (Bài 2)
        self.metadata_index = {} 
        self.feature_vectors = []
        self.audio_ids = []
        # Thuật toán tìm kiếm láng giềng gần nhất (Phục vụ AudioSQL - Bài 3)
        self.nn_model = NearestNeighbors(n_neighbors=1, metric='cosine')

    def extract_primitive_features(self, file_path):
        """Hàm nguyên thủy (Bài 1): Trích xuất đặc trưng âm thanh"""
        y, sr = librosa.load(file_path, duration=5.0)
        
        # 1. MFCCs (Đặc trưng về âm sắc)
        mfcc = np.mean(librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13).T, axis=0)
        # 2. Spectral Rolloff (Đặc trưng về độ cao/tần số)
        rolloff = np.mean(librosa.feature.spectral_rolloff(y=y, sr=sr))
        # 3. Zero Crossing Rate (Đặc trưng về độ nhiễu)
        zcr = np.mean(librosa.feature.zero_crossing_rate(y))
        
        # Kết hợp thành 1 Feature Vector duy nhất
        return np.hstack([mfcc, rolloff, zcr])

    def insert_audio(self, audio_id, file_path, label):
        """Thêm dữ liệu vào Index (Bài 4)"""
        features = self.extract_primitive_features(file_path)
        
        self.metadata_index[audio_id] = {
            "path": file_path,
            "label": label,
            "features": features
        }
        self.audio_ids.append(audio_id)
        self.feature_vectors.append(features)
        print(f"Đã lập chỉ mục: {audio_id} | Nhãn: {label}")

    def build_search_index(self):
        """Xây dựng mô hình truy vấn nhanh"""
        self.nn_model.fit(self.feature_vectors)

    def audio_sql_query(self, query_file_path):
        """Mô phỏng AudioSQL: SELECT * FROM db WHERE SIMILAR TO query_file"""
        query_features = self.extract_primitive_features(query_file_path).reshape(1, -1)
        distances, indices = self.nn_model.kneighbors(query_features)
        
        match_id = self.audio_ids[indices[0][0]]
        result = self.metadata_index[match_id]
        return result, distances[0][0]

# --- TRIỂN KHAI VỚI 3 FILE CỦA BẠN ---

db = AudioDatabaseSystem()

# Giả sử bạn để file trong thư mục 'data'
db.insert_audio("ID_001", "data/audio_1-100210-A-36.wav", "Vacuum Cleaner")
db.insert_audio("ID_002", "data/audio_1-100038-A-14.wav", "Insects/Chirping")
db.insert_audio("ID_003", "data/audio_1-100032-A-0.wav", "Dog Barking")

db.build_search_index()

# Test truy vấn: Tìm âm thanh giống với File 2 nhất (Kết quả phải là Dog Barking)
print("\n--- THỰC THI TRUY VẤN TƯƠNG TỰ ---")
result, score = db.audio_sql_query("data/audio_1-100032-A-0.wav")
print(f"Kết quả tìm thấy: {result['label']} (Độ lệch: {score:.4f})")