import java.util.Scanner;

public class AffineCipher {

    // Greatest Common Divisor (Euclidean algorithm)
    static int gcd(int a, int b) {
        while (b != 0) {
            int t = a % b;
            a = b;
            b = t;
        }
        return a;
    }

    // Modular multiplicative inverse of a mod 26 (try values from 1 to 25)
    static int modInverse(int a) {
        a = ((a % 26) + 26) % 26;
        for (int i = 1; i < 26; i++) {
            if ((a * i) % 26 == 1) {
                return i;
            }
        }
        return -1; // never happens if a is coprime with 26
    }

    // C = (a * P + b) % 26
    static String encrypt(String text, int a, int b) {
        StringBuilder result = new StringBuilder();
        for (char ch : text.toCharArray()) {
            int p = ch - 'A';
            int c = (a * p + b) % 26;
            result.append((char) (c + 'A'));
        }
        return result.toString();
    }

    // P = a^-1 * (C - b + 26) % 26
    static String decrypt(String text, int a, int b) {
        int aInv = modInverse(a);
        StringBuilder result = new StringBuilder();
        for (char ch : text.toCharArray()) {
            int c = ch - 'A';
            int p = (aInv * (c - b + 26)) % 26;
            result.append((char) (p + 'A'));
        }
        return result.toString();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter The two keys (a, b) in 2 separate lines:");
        int a = sc.nextInt();
        int b = sc.nextInt();

        // Check that a is coprime with 26, else print error and stop
        if (gcd(a, 26) != 1) {
            System.out.println("Error: 'a' must be coprime with 26");
            return;
        }

        System.out.print("Enter 1 for Encryption, 2 for Decryption: ");
        int choice = sc.nextInt();

        if (choice == 1) {
            System.out.print("Enter UpperCase text to encrypt, without spaces: ");
            String text = sc.next().toUpperCase();
            System.out.println("Encrypted = " + encrypt(text, a, b));
        } else if (choice == 2) {
            System.out.print("Enter UpperCase text to decrypt, without spaces: ");
            String text = sc.next().toUpperCase();
            System.out.println("Decrypted = " + decrypt(text, a, b));
        } else {
            System.out.println("Error: invalid choice, enter 1 or 2");
        }

        sc.close();
    }
}
