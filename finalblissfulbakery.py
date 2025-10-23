
from tkinter import * # mengunggah aplikasi tkinter
import random #untuk membuat angka acak
import time #library untuk program mengunggah waktu reaal time
from tkinter import messagebox #library ini untuk menampilkan message box untuk suatu pesan
from tkinter import filedialog #untuk membuka dan menyimpan file
from PIL import ImageTk, Image #untuk upload gambar
import csv # menyimpan file csv
import string

# DATA LOGIN KASIR
USER_KASIRBLISSFUL = {"kasir": "12345"}
def login(event=None):
    username = entry_username.get()
    password = entry_password.get()
    if username in USER_KASIRBLISSFUL and USER_KASIRBLISSFUL[username] == password:
        messagebox.showinfo("Login Berhasil", f"Selamat datang, {username}!")
        root.destroy()  # Menutup window login
        open_kasir()  # Fungsi untuk membuka halaman kasir
    else:
        messagebox.showerror("Login Gagal", "Username atau password salah!")

####################APLIKASI LOGIN###########################################
# Setup Window Login
root = Tk()
# Set fullscreen
root.title("Login Kasir")
root.geometry("1275x720")
root.configure(bg="#ea6b0a")
# Load gambar
bg_image = Image.open("C:\\Users\\LENOVO\\Documents\\toko roti\\Resep-Roti-Pisang-Cokelat.jpg")
bg_image = bg_image.resize((1275, 720))
bg_photo = ImageTk.PhotoImage(bg_image)
# Tambahkan Label sebagai background
bg_label = Label(root, image=bg_photo)
bg_label.place(relwidth=1, relheight=1)  # Memastikan gambar memenuhi seluruh window
bg_label.image = bg_photo
frame = Frame(root, padx=20, pady=20)
frame.pack(expand=True)
topFrame=Frame(root,bd=10,relief=RIDGE,bg='white') # frame judul
topFrame.pack(side=TOP)
labelTitle = Label(
    topFrame, text="SELAMAT DATANG DI Blissful'S Bakery",
    font=('Castellar', 39, 'bold'), fg='#fde4c3', bg='#302a18', bd=15, width=30
)
labelTitle.grid(row=0, column=0, columnspan=11, sticky="ew")
# Label dan Entry Username
Label(frame, text="Username:", font=("TimesNewRoman", 20), relief=RIDGE, bg='gray').pack()
entry_username = Entry(frame, font=("Calibri", 20), width=20)
entry_username.pack(padx=10, pady=5)
# Label dan Entry Password
Label(frame, text="Password:", font=("TimesNewRoman", 20), relief=RIDGE, bg='gray').pack()
entry_password = Entry(frame, font=("Calibri", 20), width=20, show="*")  # Menyembunyikan password saat diketik
entry_password.pack(padx=10, pady=5)
# label login
Button(frame, text="Login", command=login,bg='gray').pack(pady=10)
# start
# memasang tombol enter ke fungsi login
entry_username.bind("<Return>", login)
entry_password.bind("<Return>", login)
entry_username.focus_set()  # Memastikan fokus awal ada di username
# membuat fungsi naik turun
def focus_password(event=None):
    entry_password.focus_set()  # Memindahkan fokus ke input password
def focus_username(event=None):
    entry_username.focus_set()  # Memindahkan fokus kembali ke input username
# Bind tombol panah atas dan bawah
entry_username.bind("<Down>", focus_password)  # Tekan ↓ untuk pindah ke password
entry_password.bind("<Up>", focus_username)    # Tekan ↑ untuk kembali ke username
# nice


############### APLIKASI KASIR #############################
#Membuat Frame aplikasi kasir
def open_kasir ():   
    root =Tk()
    root.geometry("1360x720+0+0") # menentukan ukuran window aplikasi
    root.resizable(0,0)
    root.title("Bakery Polines") # nama aplikasi

    root.config(bg="#FFA200") # warna dasar / background
    bg_foto = Image.open("C:\\Users\\LENOVO\\Documents\\toko roti\\Resep-Roti-Pisang-Cokelat.jpg")
    bg_foto = bg_foto.resize((1360, 720))
    bg_photo = ImageTk.PhotoImage(bg_foto)
    # Tambahkan Label sebagai background
    bg_label = Label(root, image=bg_photo)
    bg_label.place(relwidth=1, relheight=1)  # Memastikan gambar memenuhi seluruh window
    bg_label.image = bg_photo  
    topFrame = Frame(root, bd=10, relief=RIDGE, bg='white', width=1360)
    topFrame.pack(side=TOP)
    #label judul
    topFrame=Frame(root,bd=10,relief=RIDGE,bg='white') # frame judul
    topFrame.pack(side=TOP)
    labelTitle=Label(topFrame,text="blissful's Bakery",font=('Castellar',39,'bold'),fg='#fde4c3',bg='#302a18', bd=15,width=33) #judul aplikasi
    labelTitle.grid(row=0,column=10)
# batas Frame aplikasi

# VARIABLE MENU PADA TOKO
# Menentukan variables
    var1 =IntVar()
    var2 =IntVar()
    var3 =IntVar()
    var4 =IntVar()
    var5 = IntVar()
    var6 = IntVar()
    var7 = IntVar()
    var8 = IntVar()
    var9 = IntVar()
    var10 = IntVar()
    var11 = IntVar()
    var12 = IntVar()
    var13 = IntVar()
    var14 = IntVar()
    var15 = IntVar()
    var16 = IntVar()
    var17 = IntVar()
    var18 = IntVar()
    var19 = IntVar()
    var20 = IntVar()
    var21 = IntVar()
    var22 = IntVar()

    # variabel menu roti
    e_roticoklat = StringVar()
    e_rotikeju = StringVar()
    e_rotipisang = StringVar()
    e_donatgula = StringVar()
    e_croissant = StringVar()
    # Variabel menu minuman
    e_jusapel = StringVar()
    e_lemontea = StringVar()
    e_milktea = StringVar()
    e_kopihitam = StringVar()
    e_vanillalatte = StringVar()
    e_airmineral = StringVar()

    # Variabel menu tambahan
    e_kejuextra = StringVar()
    e_coklatextra = StringVar()
    e_susukentalmanis = StringVar()
    e_stroberi = StringVar()
    e_icecream = StringVar()

    # Variabel harga dalam struk
    hargadarirotivar = StringVar()
    hargadariminumanvar = StringVar()
    hargadaritambahanvar = StringVar()
    subtotalvar = StringVar()
    totalcostvar = StringVar()

    # pembayaran 
    pembayaranVar = StringVar()

    # variabel Harga dalam struk
    hargadarirotivar=StringVar()#17
    hargadariminumanvar=StringVar()#18
    hargadaritambahanvar=StringVar()#19
    subtotalvar=StringVar()#20
    totalcostvar=StringVar()#21
    pembayaranVar = StringVar() # 22
    kembalianVar = StringVar() # 23

    # membuat tampilan awal nya adalah terpasang 0
    e_roticoklat.set('0') #var1
    e_croissant.set('0') #var2
    e_rotikeju.set('0') #var3
    e_rotipisang.set('0') #var4
    e_donatgula.set('0') #var5
    e_jusapel.set('0') 
    e_lemontea.set('0')
    e_milktea.set('0')
    e_kopihitam.set('0')
    e_vanillalatte.set('0')
    e_airmineral.set('0')
    e_kejuextra.set('0')
    e_coklatextra.set('0')
    e_susukentalmanis.set('0')
    e_stroberi.set('0')
    e_icecream.set('0')

    # FUNGSI
    # Awal fungsi perhitungan harga total
    def totalcost():
        # mengglobalkan beberapa variable terlebih dahulu
        global hargadariroti,hargadariminuman,hargadaritambahan,subtotalItems
        if var1.get() != 0 or var2.get() != 0 or var3.get() != 0 or var4.get() != 0 or var5.get() != 0 or \
            var6.get() != 0 or var7.get() != 0 or var8.get() != 0 or var9.get() != 0 or var10.get() != 0 or\
            var11.get() != 0 or var12.get() != 0 or var13.get() != 0 or var14.get() != 0 or var15.get() != 0 or \
            var16.get() != 0 or var17.get() != 0 or var18.get() != 0 or var19.get() != 0 or var20.get() != 0 or \
            var21.get() != 0 or var22.get() != 0:
            # MENU 1
            item1=int(e_roticoklat.get())
            item2=int(e_croissant.get())
            item3=int(e_rotikeju.get())
            item4=int(e_rotipisang.get())
            item5=int(e_donatgula.get())
            # MENU 2
            item10=int(e_jusapel.get())
            item11=int(e_lemontea.get())
            item12=int(e_milktea.get())
            item13=int(e_kopihitam.get())
            item14=int(e_vanillalatte.get())
            item15=int(e_airmineral.get())
            # MENU 3
            item19=int(e_kejuextra.get())
            item20=int(e_coklatextra.get())
            item21=int(e_susukentalmanis.get())
            item22=int(e_stroberi.get())
            item23=int(e_icecream.get())
            
            # HARGA TOTAL 
            hargadariroti=(item1*7000) + (item2*12000) + (item3*8000) + (item4*8500) + (item5*5000) 

            hargadariminuman=(item10*10000) + (item11*5000) + (item12*10000) + (item13*5000) + (item14*15000) + (item15*4000)

            hargadaritambahan=(item19*2000) + (item20*3000) + (item21*4000) + (item22*5000) + (item23*6000) 

            hargadarirotivar.set(str(hargadariroti))
            hargadariminumanvar.set(str(hargadariminuman))
            hargadaritambahanvar.set(str(hargadaritambahan))
            subtotalItems=hargadariroti+hargadariminuman+hargadaritambahan
            subtotalvar.set(str(subtotalItems))
            # pembayaranVar.set()
            # kembalianVar.set()

        else:
            messagebox.showerror('Error','Tidak ada item yang dipilih')
    # menghitung kembalian 

    def hitung_kembalian(event=None):
        try:
            pembayaran = int(pembayaranVar.get())  # Ambil jumlah uang dari input
            total_harga = subtotalItems # Ambil total harga dari transaksi
            kembalian = pembayaran - total_harga if pembayaran >= total_harga else 0

            if pembayaran < total_harga:
                messagebox.showerror("Error", "Uang tidak cukup!")
            else:
                LabelPembayaran.config(text=f"Kembalian: Rp {kembalian}")
                messagebox.showinfo("Sukses", f"Transaksi berhasil! Kembalian Rp {kembalian}")
        except ValueError:
            messagebox.showerror("Error", "Masukkan angka yang valid!")
                
# awal fungsi cetak struk
    def struk():
        global struknumber,date
        if hargadarirotivar.get() != '' or hargadariminumanvar.get() != '' or hargadaritambahanvar.get() != '':
            textStruk.delete(1.0,END)
            x=random.randint(100,10000)
            struknumber='BILL'+str(x)
            date=time.strftime('%d/%m/%Y')
            textStruk.insert(END,'Resep Ref:\t        '+struknumber+'\t         '+date+'\n')
            textStruk.insert(END,'******************\n')
            textStruk.insert(END,'Items:\t\t          Harga Total (Rp)\n')
            textStruk.insert(END,'******************\n')

                    # **Mengambil nilai pembayaran dari Entry sebelum mencetak ke struk**
# Ambil total pembayaran dan hitung kembalian
            total_dibayar = int(pembayaranVar.get()) if pembayaranVar.get() else 0
            total_harga_akhir = hargadariroti + hargadariminuman + hargadaritambahan
            kembalian_baru = total_dibayar - total_harga_akhir if total_dibayar >= total_harga_akhir else 0

            # Simpan nilai kembalian ke variabel
            kembalianVar.set(str(kembalian_baru))

            if e_roticoklat.get()!='0':
                textStruk.insert(END,f'roticoklat\t\t\tRp. {int(e_roticoklat.get())*8000}\n\n')
            if e_croissant.get()!='0':
                textStruk.insert(END,f'croissant\t\t\tRp. {int(e_croissant.get())*12000}\n\n')
            if e_rotikeju.get()!='0':
                textStruk.insert(END,f'rotikeju\t\t\tRp. {int(e_rotikeju.get())*8000}\n\n')
            if e_rotipisang.get() != '0':
                textStruk.insert(END, f'rotipisang:\t\t\tRp. {int(e_rotipisang.get()) * 8500}\n\n')
            if e_donatgula.get() != '0':
                textStruk.insert(END, f'donatgula:\t\t\tRp. {int(e_donatgula.get()) * 5000}\n\n')


            if e_jusapel.get() != '0':
                textStruk.insert(END, f'jusapel:\t\t\tRp. {int(e_jusapel.get()) * 10000}\n\n')
            if e_lemontea.get() != '0':
                textStruk.insert(END, f'lemon tea:\t\t\tRp. {int(e_lemontea.get()) * 5000}\n\n')
            if e_milktea.get() != '0':
                textStruk.insert(END, f'milktea:\t\t\tRp. {int(e_milktea.get()) * 10000}\n\n')
            if e_kopihitam.get() != '0':
                textStruk.insert(END, f'kopihitam:\t\t\tRp. {int(e_kopihitam.get()) * 5000}\n\n')
            if e_vanillalatte.get() != '0':
                textStruk.insert(END, f'vanilla latte :\t\t\tRp. {int(e_vanillalatte.get()) * 15000}\n\n')
            if e_airmineral.get() != '0':
                textStruk.insert(END, f'air mineral:\t\t\tRp. {int(e_airmineral.get()) * 4000}\n\n')

        
            if e_kejuextra.get() != '0':
                textStruk.insert(END, f'kejuextra:\t\t\tRp. {int(e_kejuextra.get()) * 2000}\n\n')
            if e_coklatextra.get() != '0':
                textStruk.insert(END, f'coklatextra:\t\t\tRp. {int(e_coklatextra.get()) * 3000}\n\n')
            if e_susukentalmanis.get() != '0':
                textStruk.insert(END, f'icecream:\t\t\tRp. {int(e_susukentalmanis.get()) * 4000}\n\n')
            if e_stroberi.get() != '0':
                textStruk.insert(END, f'donuts:\t\t\tRp. {int(e_stroberi.get()) * 5000}\n\n')
            if e_icecream.get() != '0':
                textStruk.insert(END, f'choco cupcake:\t\t\tRp. {int(e_icecream.get()) * 6000}\n\n')
            textStruk.insert(END,'******************\n')
            if hargadarirotivar.get()!='Rp 0':
                textStruk.insert(END,f'Harga dari    roti\t\t\tRp. {hargadariroti}\n\n')
            if hargadariminumanvar.get() != 'Rp 0':
                textStruk.insert(END,f'Harga dari minuman\t\t\tRp. {hargadariminuman}\n\n')
            if hargadaritambahanvar.get() != 'Rp 0':
                textStruk.insert(END,f'Harga dari tambahan\t\t\tRp. {hargadaritambahan}\n\n')
            if pembayaranVar.get() != 'Rp 0':
                textStruk.insert(END,f'Total  Dibayar\t\t\tRp. {total_dibayar}\n\n')
            if pembayaranVar.get() != 'Rp 0':
                textStruk.insert(END,f'Kembalian Anda \t\t\tRp. {kembalian_baru}\n\n')

            #     if hargadaritambahanvar.get() != 'Rp 0':
            # textStruk.insert(END,f'Harga dari tambahan\t\t\tRp. {hargadaritambahan}\n\n')
            textStruk.insert(END, f'Total Harga\t\t\tRp. {subtotalItems}\n\n')
            textStruk.insert(END,'*****************************\n')
            textStruk.insert(END,'Terimkasih Sudah Berkunjung\t')
        else :
            messagebox.showerror('Error','Tidak ada item yang dipilih')

    # batas fungsi cetak struk

    # # awal fungsi simpan dalam perangkat
    # def save ():
    #     if textStruk.get(1.0,END)=='\n':
    #         pass
    #     else:
    #         # HANYA DALAM EXTENSION FILE .txt
    #         url=filedialog.asksaveasfile(mode='w',defaultextension='.txt') 
    #         if url==None:
    #             pass
    #         else:

    #             bill_data=textStruk.get(1.0,END)
    #             url.write(bill_data)
    #             url.close()
    #             messagebox.showinfo('Informasi','Struk Anda berhasil disimpan')
    # # Batas fungsi simpan dalam perangkat 

    def simpan_csv():
        if textStruk.get(1.0, END).strip() == "":
            messagebox.showerror("Error", "Struk kosong, tidak dapat disimpan!")
            return

        file_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")])
        if file_path:
            with open(file_path, mode="w", newline="") as file:
                writer = csv.writer(file)
                # Header utama: Nomor Struk dan Tanggal
                writer.writerow(["============================"])
                writer.writerow(["Nomor Struk", f"BILL{struknumber}"])
                writer.writerow(["Tanggal", date])
                writer.writerow(["============================"])
                writer.writerow([])  # Baris kosong untuk pemisah
                # Mengambil data transaksi dari struk
                total_harga_akhir = 0  
                items = [
                    ("Roti Coklat", e_roticoklat.get(), 8000),
                    ("Croissant", e_croissant.get(), 12000),
                    ("Roti Keju", e_rotikeju.get(), 8000),
                    ("Roti Pisang", e_rotipisang.get(), 8500),
                    ("Donat Gula", e_donatgula.get(), 5000),
                    ("Jus Apel", e_jusapel.get(), 10000),
                    ("Lemon Tea", e_lemontea.get(), 5000),
                    ("Milk Tea", e_milktea.get(), 10000),
                    ("Kopi Hitam", e_kopihitam.get(), 5000),
                    ("Vanilla Latte", e_vanillalatte.get(), 15000),
                    ("Air Mineral", e_airmineral.get(), 4000),
                    ("Keju Extra", e_kejuextra.get(), 2000),
                    ("Coklat Extra", e_coklatextra.get(), 3000),
                    ("Susu Kental Manis", e_susukentalmanis.get(), 4000),
                    ("Stroberi", e_stroberi.get(), 5000),
                    ("Ice Cream", e_icecream.get(), 6000)
                ]

                for item, jumlah, harga in items:
                    if jumlah != "0":
                        subtotal = int(jumlah) * harga
                        total_harga_akhir += subtotal  
                        writer.writerow(["Item" ,"","",item,"Jumlah","","", jumlah,"Harga Satuan","","", harga,"Total Harga","","", subtotal])

                # Baris kosong untuk pemisah
                writer.writerow([])

                # Tambahkan total harga, total dibayar, dan kembalian di bagian bawah
                total_dibayar = pembayaranVar.get()
                kembalian = int(total_dibayar) - total_harga_akhir if int(total_dibayar) >= total_harga_akhir else 0

                writer.writerow(["============================"])
                # writer.writerow(["Nomor Struk", f"BILL{struknumber}"])
                # writer.writerow(["Tanggal", date])
                # writer.writerow(["Item", items])
                # writer.writerow(["Jumlah", jumlah])
                writer.writerow(["Total Harga", "", "", total_harga_akhir])
                writer.writerow(["Total Dibayar", "", "", total_dibayar])
                writer.writerow(["Kembalian", "", "", kembalian])

                writer.writerow(["============================"])

            messagebox.showinfo("Informasi", "Struk berhasil disimpan!")


    # awal fungsi reset
    def reset():
        textStruk.delete(1.0,END)
        e_roticoklat.set('0')
        e_croissant.set('0')
        e_rotikeju.set('0')
        e_rotipisang.set('0')
        e_donatgula.set('0')

        e_jusapel.set('0')
        e_lemontea.set('0')
        e_milktea.set('0')
        e_kopihitam.set('0')
        e_vanillalatte.set('0')
        e_airmineral.set('0')

        e_kejuextra.set('0')
        e_coklatextra.set('0')
        e_susukentalmanis.set('0')
        e_stroberi.set('0')
        e_icecream.set('0')
        # batas untuk variables
        textroticoklat.config(state=DISABLED)
        textcroissant.config(state=DISABLED)
        textrotikeju.config(state=DISABLED)
        textdonatgula.config(state=DISABLED)
        textrotipisang.config(state=DISABLED)

        textjusapel.config(state=DISABLED)
        textlemontea.config(state=DISABLED)
        textmilktea.config(state=DISABLED)
        textkopihitam.config(state=DISABLED)
        textvanillalatte.config(state=DISABLED)
        textairmineral.config(state=DISABLED)

        textkejuextra.config(state=DISABLED)
        textcoklatextra.config(state=DISABLED)
        textstroberi.config(state=DISABLED)
        texticecream.config(state=DISABLED)
        textstroberi.config(state=DISABLED)
        textsusukentalmanis.config(state=DISABLED)

        textPembayaran.config(state=DISABLED)

        var1.set(0)
        var2.set(0)
        var3.set(0)
        var4.set(0)
        var5.set(0)
        var6.set(0)
        var7.set(0)
        var8.set(0)
        var9.set(0)
        var10.set(0)
        var11.set(0)
        var12.set(0)
        var13.set(0)
        var14.set(0)
        var15.set(0)
        var16.set(0)
        var17.set(0)
        var18.set(0)
        var19.set(0)
        var20.set(0)
        var21.set(0)
        var22.set(0)

        hargadarirotivar.set('')
        hargadariminumanvar.set('')
        hargadaritambahanvar.set('')
        subtotalvar.set('')
        # totalcostvar.set('')
        pembayaranVar.set('')

    # batas fungsi reset


    # mengaktifkan fungsi entry menu roti
    def roticoklat():
        if var1.get()==1:
            textroticoklat.config(state=NORMAL)
            textroticoklat.delete(0,END)
            textroticoklat.focus()
        else:
            textroticoklat.config(state=DISABLED)
            e_roticoklat.set('0')
    def croissant():
        if var2.get()==1:
            textcroissant.config(state=NORMAL)
            textcroissant.delete(0,END)
            textcroissant.focus()
        else:
            textcroissant.config(state=DISABLED)
            e_croissant.set('0')
    def rotikeju():
        if var3.get()==1:
            textrotikeju.config(state=NORMAL)
            textrotikeju.delete(0,END)
            textrotikeju.focus()
        else:
            textrotikeju.config(state=DISABLED)
            e_rotikeju.set('0')
    def rotipisang():
        if var4.get()==1:
            textrotipisang.config(state=NORMAL)
            textrotipisang.delete(0,END)
            textrotipisang.focus()
        else:
            textrotipisang.config(state=DISABLED)
            e_rotipisang.set('0')
    def donatgula ():
        if var5.get()==1:
            textdonatgula.config(state=NORMAL)
            textdonatgula.delete(0,END)
            textdonatgula.focus()
        else:
            textdonatgula.config(state=DISABLED)
            e_donatgula.set('0')


    # mengaktifkan entry menu minuman
    def jusapel():
        if var6.get()==1:
            textjusapel.config(state=NORMAL)
            textjusapel.delete(0,END)
            textjusapel.focus()
        else:
            textjusapel.config(state=DISABLED)
            e_jusapel.set('0')

    def lemontea():
        if var7.get()==1:
            textlemontea.config(state=NORMAL)
            textlemontea.focus()
            textlemontea.delete(0, END)
        else:
            textlemontea.config(state=DISABLED)
            e_lemontea.set('0')

    def milktea():
        if var8.get()==1:
            textmilktea.config(state=NORMAL)
            textmilktea.delete(0,END)
            textmilktea.focus()
        else:
            textmilktea.config(state=DISABLED)
            e_milktea.set('0')

    def kopihitam():
        if var9.get()==1:
            textkopihitam.config(state=NORMAL)
            textkopihitam.delete(0,END)
            textkopihitam.focus()
        else:
            textkopihitam.config(state=DISABLED)
            e_kopihitam.set('0')

    def vanillalatte():
        if var10.get()==1:
            textvanillalatte.config(state=NORMAL)
            textvanillalatte.delete(0,END)
            textvanillalatte.focus()
        else:
            textvanillalatte.config(state=DISABLED)
            e_vanillalatte.set('0')

    def airmineral():
        if var11.get()==1:
            textairmineral.config(state=NORMAL)
            textairmineral.delete(0,END)
            textairmineral.focus()
        else:
            textairmineral.config(state=DISABLED)
            e_airmineral.set('0')

    # mengaktifkan entry menu tambahan
    def kejuextra():
        if var12.get() == 1:
            textkejuextra.config(state=NORMAL)
            textkejuextra.focus()
            textkejuextra.delete(0, END)
        else:
            textkejuextra.config(state=DISABLED)
            e_kejuextra.set('0')

    def coklatextra():
        if var13.get() == 1:
            textcoklatextra.config(state=NORMAL)
            textcoklatextra.delete(0, END)
            textcoklatextra.focus()
        else:
            textcoklatextra.config(state=DISABLED)
            e_coklatextra.set('0')

    def susukentalmanis():
        if var14.get() == 1:
            textsusukentalmanis.config(state=NORMAL)
            textsusukentalmanis.delete(0, END)
            textsusukentalmanis.focus()
        else:
            textsusukentalmanis.config(state=DISABLED)
            e_susukentalmanis.set('0')

    def stroberi():
        if var15.get() == 1:
            textstroberi.config(state=NORMAL)
            textstroberi.delete(0, END)
            textstroberi.focus()
        else:
            textstroberi.config(state=DISABLED)
            e_stroberi.set('0')

    def icecream():
        if var16.get() == 1:
            texticecream.config(state=NORMAL)
            texticecream.delete(0, END)
            texticecream.focus()
        else:
            texticecream.config(state=DISABLED)
            e_icecream.set('0')


# FRAME KIRI
# Membuat frame kiri untuk menu toko
    menuFrame=Frame(root,bd=10,relief=RIDGE,bg='black')
    menuFrame.pack(side=LEFT)

    hargaFrame=Frame(menuFrame,bd=9,relief=RIDGE,bg='#050206',pady=12)
    hargaFrame.pack(side=BOTTOM)

    rotiFrame=LabelFrame(menuFrame,text=' Roti ',font=('Castellar',19,'bold'),bd=10,relief=RIDGE,fg='#2f2f2f', bg='#f6f6f6')
    rotiFrame.pack(side=LEFT)

    minumanFrame=LabelFrame(menuFrame,text=' Minuman ',font=('Castellar',19,'bold'),bd=10,relief=RIDGE,fg='#2f2f2f', bg='#f6f6f6')
    minumanFrame.pack(side=LEFT)

    tambahanFrame=LabelFrame(menuFrame,text=' Tambahan ',font=('Castellar',19,'bold'),bd=10,relief=RIDGE,fg='#2f2f2f', bg='#f6f6f6')
    tambahanFrame.pack(side=LEFT)



# batas frame kiri (menu TOKO)
    # membuat tampilan daftar menu roti
    roticoklat=Checkbutton(rotiFrame,text=' Roti Coklat ',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var1,
                            command=roticoklat, bg='#f6f6f6')
    roticoklat.grid(row=0,column=0,sticky=W)

    croissant=Checkbutton(rotiFrame,text=' Croissant ',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var2,
                            command=croissant, bg='#f6f6f6')
    croissant.grid(row=1,column=0,sticky=W)

    rotikeju=Checkbutton(rotiFrame,text=' Roti Keju ',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var3,
                            command=rotikeju, bg='#f6f6f6')
    rotikeju.grid(row=2,column=0,sticky=W)

    rotipisang=Checkbutton(rotiFrame,text=' Roti Pisang ',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var4,
                            command=rotipisang, bg='#f6f6f6')
    rotipisang.grid(row=3,column=0,sticky=W)

    donatgula=Checkbutton(rotiFrame,text=' Donat Gula ',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var5,
                            command=donatgula, bg='#f6f6f6')
    donatgula.grid(row=4,column=0,sticky=W)

    # menambahkan fields entri untuk item roti
    textroticoklat=Entry(rotiFrame,font=('Calibri','16','bold'),bd=7,width=8,state=DISABLED,textvar=e_roticoklat)
    textroticoklat.grid(row=0,column=1)

    textcroissant=Entry(rotiFrame,font=('Calibri','16','bold'),bd=7,width=8,state=DISABLED,textvar=e_croissant)
    textcroissant.grid(row=1,column=1)

    textrotikeju=Entry(rotiFrame,font=('Calibri','16','bold'),bd=7,width=8,state=DISABLED,textvar=e_rotikeju)
    textrotikeju.grid(row=2,column=1)

    textrotipisang=Entry(rotiFrame,font=('Calibri','16','bold'),bd=7,width=8,state=DISABLED,textvar=e_rotipisang)
    textrotipisang.grid(row=3,column=1)

    textdonatgula=Entry(rotiFrame,font=('Calibri','16','bold'),bd=7,width=8,state=DISABLED,textvar=e_donatgula)
    textdonatgula.grid(row=4,column=1)


    # membuat tampilan daftar menu minuman
    jusapel=Checkbutton(minumanFrame,text='Jus Apel',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var6,
                            command=jusapel, bg='#f6f6f6')
    jusapel.grid(row=0,column=0,sticky=W)

    lemontea=Checkbutton(minumanFrame,text='Lemon Tea',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var7,
                            command=lemontea, bg='#f6f6f6')
    lemontea.grid(row=1,column=0,sticky=W)

    milktea=Checkbutton(minumanFrame,text='Milk Tea',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var8,
                            command=milktea, bg='#f6f6f6')
    milktea.grid(row=2,column=0,sticky=W)

    kopihitam=Checkbutton(minumanFrame,text='Kopi Hitam',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var9,
                            command=kopihitam, bg='#f6f6f6')
    kopihitam.grid(row=3,column=0,sticky=W)

    vanillalatte=Checkbutton(minumanFrame,text='Vanilla Latte',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var10,
                            command=vanillalatte, bg='#f6f6f6')
    vanillalatte.grid(row=4,column=0,sticky=W)

    airmineral=Checkbutton(minumanFrame,text='Air Mineral',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var11,
                            command=airmineral, bg='#f6f6f6')
    airmineral.grid(row=5,column=0,sticky=W)

    # menambahkan fields entri untuk item minuman
    textjusapel=Entry(minumanFrame,font=('Calibri','16','bold'),bd=7,width=7,state=DISABLED,textvar=e_jusapel)
    textjusapel.grid(row=0,column=1)

    textlemontea=Entry(minumanFrame,font=('Calibri','16','bold'),bd=7,width=7,state=DISABLED,textvar=e_lemontea)
    textlemontea.grid(row=1,column=1)

    textmilktea=Entry(minumanFrame,font=('Calibri','16','bold'),bd=7,width=7,state=DISABLED,textvar=e_milktea)
    textmilktea.grid(row=2,column=1)

    textkopihitam=Entry(minumanFrame,font=('Calibri','16','bold'),bd=7,width=7,state=DISABLED,textvar=e_kopihitam)
    textkopihitam.grid(row=3,column=1)

    textvanillalatte=Entry(minumanFrame,font=('Calibri','16','bold'),bd=7,width=7,state=DISABLED,textvar=e_vanillalatte)
    textvanillalatte.grid(row=4,column=1)

    textairmineral=Entry(minumanFrame,font=('Calibri','16','bold'),bd=7,width=7,state=DISABLED,textvar=e_airmineral)
    textairmineral.grid(row=5,column=1)



    # membuat tampilan daftar menu tambahan
    kejuextra=Checkbutton(tambahanFrame,text='Keju Extra',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var12,
                command=kejuextra, bg='#f6f6f6')
    kejuextra.grid(row=0,column=0,sticky=W)

    coklatextra=Checkbutton(tambahanFrame,text='Coklat Extra',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var13,
                command=coklatextra, bg='#f6f6f6')  
    coklatextra.grid(row=1,column=0,sticky=W)

    susukentalmanis=Checkbutton(tambahanFrame,text='Susu Kental Manis',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var14,
                command=susukentalmanis, bg='#f6f6f6')
    susukentalmanis.grid(row=2,column=0,sticky=W)

    stroberi=Checkbutton(tambahanFrame,text='Stroberi',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var15,
                command=stroberi, bg='#f6f6f6')
    stroberi.grid(row=3,column=0,sticky=W)

    icecream=Checkbutton(tambahanFrame,text='Ice Cream',font=('Calibri',16,'bold'),onvalue=1,offvalue=0,variable=var16,
                command=icecream, bg='#f6f6f6')
    icecream.grid(row=4,column=0,sticky=W)

    # menambahkan fields entri untuk item tambahan
    textkejuextra = Entry(tambahanFrame, font=('Calibri','16','bold'),bd=7,width=7, state=DISABLED, textvar=e_kejuextra)
    textkejuextra.grid(row=0, column=1)

    textcoklatextra = Entry(tambahanFrame, font=('Calibri','16','bold'),bd=7,width=7, state=DISABLED, textvar=e_coklatextra)
    textcoklatextra.grid(row=1, column=1)

    textsusukentalmanis = Entry(tambahanFrame, font=('Calibri','16','bold'),bd=7,width=7, state=DISABLED, textvar=e_susukentalmanis)
    textsusukentalmanis.grid(row=2, column=1)

    textstroberi = Entry(tambahanFrame, font=('Calibri','16','bold'),bd=7,width=7, state=DISABLED, textvar=e_stroberi)
    textstroberi.grid(row=3, column=1)

    texticecream = Entry(tambahanFrame, font=('Calibri','16','bold'),bd=7,width=7, state=DISABLED, textvar=e_icecream)
    texticecream.grid(row=4, column=1)

    # FRAME KANAN
    # Membuat frame kanan untuk (Struk)
    rightFrame=Frame(root,bd=15,relief=RIDGE)
    rightFrame.pack(side=RIGHT)

    strukFrame=Frame(rightFrame,bd=1,relief=RIDGE, bg='#f0f0f0')
    strukFrame.pack()

    buttonFrame=Frame(rightFrame,bd=3,relief=RIDGE)
    buttonFrame.pack()
    # Batas frame kanan (Struk)


    # membuat label harga dan kolom entrinya
    LabelHargadariroti=Label(hargaFrame,text='    HARGA DARI ROTI', font=('Constantia',12,'bold'),bg='#050206',fg='#fde4c3')
    LabelHargadariroti.grid(row=0,column=0)

    textHargadariroti=Entry(hargaFrame,font=('Calibri',14,'bold'),bd=6,width=16,state='readonly',textvariable=hargadarirotivar)
    textHargadariroti.grid(row=0,column=1,padx=41)

    LabelHargadariMinuman=Label(hargaFrame,text='    HARGA DARI MINUMAN', font=('Constantia',12,'bold'),bg='#050206',fg='#fde4c3')
    LabelHargadariMinuman.grid(row=1,column=0)

    textHargadariMinuman=Entry(hargaFrame,font=('Calibri',14,'bold'),bd=6,width=16,state='readonly',textvariable=hargadariminumanvar)
    textHargadariMinuman.grid(row=1,column=1,padx=41)

    LabelHargadariTambahan=Label(hargaFrame,text='  HARGA DARI TAMBAHAN', font=('Constantia',12,'bold'),bg='#050206',fg='#fde4c3')
    LabelHargadariTambahan.grid(row=2,column=0)

    textHargadaritambahan=Entry(hargaFrame,font=('Calibri',14,'bold'),bd=6,width=16,state='readonly',textvariable=hargadaritambahanvar)
    textHargadaritambahan.grid(row=2,column=1,padx=41)

    LabelPembayaran=Label(hargaFrame,text='DIBAYAR', font=('Constantia',12,'bold'),bg='#050206',fg='#fde4c3')
    LabelPembayaran.grid(row=0,column=2)

    textPembayaran=Entry(hargaFrame,font=('DIBAYAR',14,'bold'),bd=6,width=16, textvariable=pembayaranVar)
    textPembayaran.grid(row=0,column=3,padx=41)
    textPembayaran.bind("<Return>")
    textPembayaran.focus_set()

     
    LabelHargaTotal=Label(hargaFrame,text='HARGA TOTAL', font=('Constantia',12,'bold'),bg='#050206',fg='#fde4c3')
    LabelHargaTotal.grid(row=2,column=2)

    textHargaTotal=Entry(hargaFrame,font=('Calibri',14,'bold'),bd=6,width=16,state='readonly',textvariable=subtotalvar)
    textHargaTotal.grid(row=2,column=3,padx=41)


    # Membuat tampilan Buttons struk (Tombol-tombol pada frame kanan)
    buttonTotal= Button(buttonFrame,text='Total',font=('arial',12,'bold'),fg='#fefefe',bg='#b38b59',bd=3,padx=12,
                        command=totalcost)
    buttonTotal.grid(row=0,column=0)

    buttonStruk= Button(buttonFrame,text='Struk/Bayar',font=('arial',12,'bold'),fg='#fefefe',bg='#b38b59',bd=3,padx=12,
                        command=struk)
    buttonStruk.grid(row=0,column=1)
    
    # buttonBayar= Button(buttonFrame,text='Bayar/Struk',font=('arial',12,'bold'),fg='#fefefe',bg='#b38b59',bd=3,padx=12,
    #                     command=struk)
    # buttonBayar.grid(row=0,column=2)

    buttonSimpan= Button(buttonFrame,text='Simpan',font=('arial',12,'bold'),fg='#fefefe',bg='#b38b59',bd=3,padx=12,
                        command=simpan_csv)
    buttonSimpan.grid(row=0,column=3)

    buttonReset= Button(buttonFrame,text='Reset',font=('arial',12,'bold'),fg='#fefefe',bg='red',bd=3,padx=12,
                command=reset)
    buttonReset.grid(row=0,column=4)


    # menentukan teks pada frame struk
    textStruk=Text(strukFrame,font=('arial',12,'bold'),bd=3,width=36,height=26)
    textStruk.grid(row=0,column=0)
    
root.mainloop()