import grpc
from concurrent import futures
import time
import pesanan_pb2
import pesanan_pb2_grpc

database_pesanan = {}

class LayananPesanMakanan(pesanan_pb2_grpc.LayananPesanMakananServicer):
    def KirimPesanan(self, request, context):
        id_pesanan = str(int(time.time()))
        database_pesanan[id_pesanan] = "Sedang disiapkan"
        
        teks_laporan = f"ID: {id_pesanan}, Makanan: {request.jumlah} {request.nama_makanan}, Tipe: {request.jenis_pesanan}, Meja: {request.nomor_meja}, Bayar: {request.pembayaran}\n"
        
        file_riwayat = open("riwayat_pesanan.txt", "a")
        file_riwayat.write(teks_laporan)
        file_riwayat.close()
        
        print(f"Pesanan masuk dan dicatat ke file riwayat_pesanan.txt dengan ID {id_pesanan}")
        return pesanan_pb2.StatusResponse(
            id_pesanan=id_pesanan, 
            status="Sukses", 
            pesan=f"Pesanan diterima dengan ID {id_pesanan}"
        )

    def CekStatus(self, request, context):
        status_saat_ini = database_pesanan.get(request.id_pesanan, "ID Pesanan tidak ditemukan")
        return pesanan_pb2.CekResponse(status=status_saat_ini)

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    pesanan_pb2_grpc.add_LayananPesanMakananServicer_to_server(LayananPesanMakanan(), server)
    server.add_insecure_port('[::]:50051')
    
    print("Server berjalan dan siap menerima pesanan...")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()