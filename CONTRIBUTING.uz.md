# UzMatch loyihasiga ilk hissangizni qo‘shish

Savollar va pull requestlarni (PR) o‘zbek yoki ingliz tilida yuborishingiz mumkin.

## 1. Vazifa tanlang

[Ochiq vazifalar](https://github.com/ravshanbek-ds/uzmatch/issues) ro‘yxatidan birini tanlang. Izohlarni o‘qing. Hali hech kim ish boshlamagan bo‘lsa, nima qilmoqchi ekaningizni yozing. Bitta PRda bitta vazifani bajaring.

## 2. Fork va yangi tarmoq yarating

GitHub’da [UzMatch](https://github.com/ravshanbek-ds/uzmatch) sahifasidan **Fork** tugmasini bosing. O‘z nusxangizda **Code → HTTPS** orqali manzilni ko‘chiring. Terminalda quyidagi buyruqlarni bajaring. Birinchi qatordagi manzilni o‘z forkingiz manziliga almashtiring.

```sh
git clone https://github.com/USERNAME/uzmatch.git
cd uzmatch
git switch -c docs/uzbek-guide main
```

Bu misol Python paketi, testlar va qo‘llanmalar uchun `main` tarmog‘idan boshlanadi. Brauzer demosini o‘zgartirsangiz, fork yaratishda **Copy the main branch only** belgisini olib tashlang va oxirgi buyruq o‘rniga `git switch -c demo/my-change origin/gh-pages` ishlating.

## 3. O‘zgarishlarni tekshiring

Python 3.10 yoki yangiroq versiyasi kerak. `main` asosidagi o‘zgarishlarni tekshirish uchun `uzmatch` papkasida quyidagi buyruqni bajaring.

```sh
python -m unittest discover -s tests -v
```

Windows’da `python` buyrug‘i topilmasa, `py -m unittest discover -s tests -v` ni sinab ko‘ring. Testlar soni o‘zgarishi mumkin. Oxirida `OK` chiqsa, testlar o‘tgan. `FAILED` chiqsa, xato ko‘rsatilgan testni tekshiring va buyruqni qayta bajaring. Demo uchun vazifada yozilgan brauzer tekshiruvlarini bajaring.

## 4. Qidiruv muammosini misol bilan tushuntiring

Masalan, apostrofsiz `qoqon` so‘rovi bilan lotin va kirill yozuvidagi shahar nomini topmoqchisiz. Oddiy qidiruv bu matnda moslik topmaydi. Apostrofni hisobga olmaslik uchun `loose=True` parametrini qo‘shing.

```python
from uzmatch import finditer

matn = "Yoʻnalishlar: Qo‘qon, Қўқон, Qarshi"
for moslik in finditer(matn, "qoqon", loose=True):
    print(moslik.start, moslik.end, matn[moslik.start : moslik.end])
```

Kutilgan natija

```text
14 20 Qo‘qon
22 27 Қўқон
```

Birinchi son moslik boshlangan indeksni, ikkinchisi esa moslikdan keyingi indeksni bildiradi. Indekslar noldan boshlanadi. Muammo haqida yozganda kutilgan va amaldagi natijalarni, Python va UzMatch versiyalarini ham ko‘rsating. Shaxsiy ma’lumotlar o‘rniga o‘ylab topilgan matndan foydalaning.

## 5. Pull request yuboring

Masalan, o‘zbekcha qo‘llanmani yangilagan bo‘lsangiz, faqat shu faylni commit qiling.

```sh
git add CONTRIBUTING.uz.md
git commit -m "Clarify the Uzbek search example"
git push -u origin docs/uzbek-guide
```

Demo ustida ishlagan bo‘lsangiz, o‘zgargan demo fayllarini commit qiling va tarmoqni git push -u origin demo/my-change bilan yuboring.

GitHub’da **Compare & pull request** tugmasini bosing. `ravshanbek-ds/uzmatch` loyihasidagi asosiy tarmoqni tekshiring. Paket va qo‘llanma uchun `main`, demo uchun `gh-pages` tanlang. Nima o‘zgarganini va qanday tekshirganingizni yozing. Vazifani to‘liq bajargan bo‘lsangiz, tavsifga `Closes #16` kabi havola qo‘shing. `16` o‘rniga o‘z vazifangiz raqamini yozing. So‘ng **Create pull request** tugmasini bosing.
