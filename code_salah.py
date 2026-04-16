# Fungsi untuk handle like
def l(u, p):
    # Cek jika status post adalah 1 (Aktif)
    if p.st == 1:
        p.likes = p.likes + 1
        # Kirim notifikasi
        print(f"User {u} menyukai postingan")
        # Update database secara manual di sini (Campur aduk)
        db.execute(f"UPDATE posts SET l = {p.likes} WHERE id = {p.id}")
        return True
    else:
        return False