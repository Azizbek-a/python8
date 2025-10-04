son1=int(input("Birinchi sonni kiriting: "))
son2=int(input("Ikkinchi sonni kiriting: "))
if son1 > 0:
    print("Birinchi son musbat")
else:
    print("Birinchi son manfiy yoki nol")
if son2 > 0:
    print("Ikkinchi son musbat")
else:
    print("Ikkinchi son manfiy yoki nol")
#2
yosh = int(input("Yoshingizni kiriting: "))
if yosh < 18:
    print("18 dan kichiksiz")
else:
    print("Xush kelibsiz!")
#3
son1=int(input("Birinchi sonni kiriting: "))
son2=int(input("Ikkinchi sonni kiriting: "))
if son1 > 0 and son2 > 0:
    print("ikalasi musbat")
else:
    print("Bitasi musbatmas")
if son1 > son2 or son2 > son1:
    print("Bir-biradan farq qiladi")
else:
    print("teng")
#4
baho=int(input("1-bahoni kiriting: "))
baho1=int(input("2-bahoni kiriting: "))
baho2=int(input("3-bahoni kiriting: "))
baho3=int(input("4-bahoni kiriting: "))
baho4=int(input("5-bahoni kiriting: "))
print(baho+baho1+baho2+baho3+baho4)
#5
togri_login = "Azizbek"
togri_parol = 123
login = input("Login kiriting: ")
parol = input("Parol kiriting: ")
if login == togri_login and parol == togri_parol:
    print("Tizimga xush kelibsiz!")
else:
    print("Xato login yoki parol")
