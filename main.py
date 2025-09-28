
import random

def play():
    print("Sayı Tahmin Oyununa Hoş Geldin!")
    print("1 ile 100 arasında seçtiğim sayıyı tahmin et!\n")
    secret = random.randint(1, 100)
    attempts = 0
    while True:
        try:
            guess = int(input("Tahminin: "))
        except ValueError:
            print("Lütfen bir tam sayı gir!")
            continue
        attempts += 1
        if guess < secret:
            print("Daha büyük söyleyeyim...\n")
        elif guess > secret:
            print("Daha küçük söyleyeyim...\n")
        else:
            print(f"Tebrikler! {attempts} denemede buldun.")
            break

def main():
    while True:
        play()
        again = input("Tekrar oynamak ister misin? (e/h): ").strip().lower()
        if again != 'e':
            print("Görüşürüz!")
            break

if __name__ == "__main__":
    main()
