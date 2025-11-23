# start 12:23

papan = []

def menu():
    while True:
        print("\n=== TIC-TAC-TOE ===\n")

        print("Aturan:")
        print("- Grid 3x3")
        print("- Pemain 1: X")
        print("- Pemain 2: O")
        print("- Menang: 3 simbol berturut-turut\n")

        print("1. Main")
        print("2. Keluar")
        opsi = int(input(">> "))
        if opsi == 1:
            inputan_kotak()
            user1 = input("\nMasukkan nama Pemain 1: ")
            user2 = input("Masukkan nama Pemain 2: ")
            main(user1, user2)
        elif opsi == 2:
            print("\nTerimakasih!")
            break
        else:
            print("\nInvalid input!")

def inputan_kotak():
    for i in range(3):
        papan.append(["-"] * 3)
    
def cetak_papan():
    print("\nGrid :")
    print("  1 2 3")
    for i in range(3):
        print(f"{i+1}", end=" ")
        for j in range(3):
            print(f"{papan[i][j]}", end=" ")
        print()

def main(p1, p2):
    total = 0
    while True:
        cetak_papan()
        print(f"\nGiliran {p1} (X)")
        baris = int(input("Masukkan baris (1-3): "))
        kolom = int(input("Masukkan kolom (1-3): "))

        if (1 <= baris <= 3) and (1 <= kolom <= 3):
            fix_baris = baris - 1
            fix_kolom = kolom - 1

            if (papan[fix_baris][fix_kolom] == "O"):
                print("\nLokasi ini sudah dipilih oleh player ke-2, anda tidak dapat menaruhnya!")
            else:
                if (papan[fix_baris][fix_kolom] == "X"):
                    print("\nLokasi ini sudah dipilih oleh anda sendiri, anda tidak dapat menaruhnya!")
                else:
                    print("\nBerhasil meletakkan!")
                    total += 1
                    papan[fix_baris][fix_kolom] = "X"
        else:
            print("\nAngka tidak valid!")
        

        if (papan[0][0] == papan[0][1] == papan [0][2] == "X") or (papan[1][0] == papan[1][1] == papan [1][2] == "X") or (papan[2][0] == papan[2][1] == papan [2][2] == "X"):
            print(f"\n{p1} menang!")
            papan.clear()
            break
        else:
            if (papan[0][0] == papan[1][0] == papan [2][0] == "X") or (papan[0][1] == papan[1][1] == papan [2][1] == "X") or (papan[0][2] == papan[1][2] == papan [2][2] == "X"):
                print(f"\n{p1} menang!")
                papan.clear()
                break
            else:
                if (papan[0][0] == papan[1][1] == papan [2][2] == "X") or (papan[0][2] == papan[1][1] == papan [2][0] == "X"):
                    print(f"\n{p1} menang!")
                    papan.clear()
                    break
                

        cetak_papan()
        print(f"\nGiliran {p2} (O)")
        baris = int(input("Masukkan baris (1-3): "))
        kolom = int(input("Masukkan kolom (1-3): "))

        if (1 <= baris <= 3) and (1 <= kolom <= 3):
            fix_baris = baris - 1
            fix_kolom = kolom - 1

            if (papan[fix_baris][fix_kolom] == "X"):
                print("\nLokasi ini sudah dipilih oleh player ke-1, anda tidak dapat menaruhnya!")
            else:
                if (papan[fix_baris][fix_kolom] == "O"):
                    print("\nLokasi ini sudah dipilih oleh anda sendiri, anda tidak dapat menaruhnya!")
                else:
                    print("\nBerhasil meletakkan!")
                    total += 1
                    papan[fix_baris][fix_kolom] = "O"
        else:
            print("\nAngka tidak valid!")


        if (papan[0][0] == papan[0][1] == papan [0][2] == "O") or (papan[1][0] == papan[1][1] == papan [1][2] == "O") or (papan[2][0] == papan[2][1] == papan [2][2] == "O"):
            print(f"\n{p2} menang!")
            papan.clear()
            break
        else:
            if (papan[0][0] == papan[1][0] == papan [2][0] == "O") or (papan[0][1] == papan[1][1] == papan [2][1] == "O") or (papan[0][2] == papan[1][2] == papan [2][2] == "O"):
                print(f"\n{p2} menang!")
                papan.clear()
                break
            else:
                if (papan[0][0] == papan[1][1] == papan [2][2] == "O") or (papan[0][2] == papan[1][1] == papan [2][0] == "O"):
                    print(f"\n{p2} menang!")
                    papan.clear()
                    break

        if total >= 9:
            print("\nPermainan berakhir dengan imbang!")
            papan.clear()
            break

if __name__ == "__main__":
    menu()