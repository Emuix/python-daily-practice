# deneme2.py — Üçgen Açıları Doğrulayıcı

## Ne Yapar?
Kullanıcıdan üç adet tam sayı açı değeri alır ve bu açıların geçerli bir üçgen oluşturup oluşturmadığını kontrol eder:
- Üç açının toplamı `180` değilse geçersiz üçgen mesajı verir.
- Toplam `180` olsa bile açılardan herhangi biri `0` veya negatifse (`<= 0`) geçersiz değer uyarısı verir.
- Tüm koşullar sağlanıyorsa geçerli bir üçgen girildiğini bildirir.

## Pratik Edilen Python Kavramları
- `input()` ile kullanıcıdan veri alma
- `int()` ile tür dönüşümü (type casting)
- Aritmetik toplama (`+`) ve karşılaştırma operatörleri (`==`, `<=`)
- Mantıksal `or` operatörü
- İç içe koşullu ifadeler (`if` / `else`)

## Nasıl Çalıştırılır?
```bash
python basics/deneme2/deneme2.py
```

## Örnek Girdi / Çıktı

**Örnek 1 (Geçerli üçgen):**
```text
1. açıyı gir: 60
2. açıyı gir: 60
3. açıyı gir: 60
Geçerli bir üçgen girdiniz!
```

**Örnek 2 (Sıfır veya negatif açı):**
```text
1. açıyı gir: 180
2. açıyı gir: 0
3. açıyı gir: 0
Geçersiz değerler (bir üçgenin açısı 0 veya negatif olamaz.)
```

**Örnek 3 (Toplam 180 değil):**
```text
1. açıyı gir: 50
2. açıyı gir: 60
3. açıyı gir: 80
Geçersiz üçgen (açıların toplamı 180 olmalıdır.)
```
