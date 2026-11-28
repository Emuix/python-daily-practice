num1 = int(input("1. açıyı gir: "))
num2 = int(input("2. açıyı gir: "))
num3 = int(input("3. açıyı gir: "))

if num1 + num2 + num3 == 180:
    if num1 <= 0 or num2 <= 0 or num3 <= 0:
        print("Geçersiz değerler (bir üçgenin açısı 0 veya negatif olamaz.)")
    else:
        print("Geçerli bir üçgen girdiniz!")
else:
    print("Geçersiz üçgen (açıların toplamı 180 olmalıdır.)")