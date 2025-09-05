package com.example.Lab1;

import java.util.Scanner;

public class FileReaderTest {

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        System.out.println("File path and content:");

        while (true) {
            System.out.print("File: ");
            String path = scanner.nextLine();
            if (path.equalsIgnoreCase("done")) {
                break;
            }

            System.out.print("Expected content: ");
            String expectedContent = scanner.nextLine();

            String content = FileReaderUtil.readTextFile(path);
            System.out.println("Content:\n" + content);

            // Файл олдохгүй бол шууд мэдэгдэл
            if (content.equals("ERROR: FILE NOT FOUND")) {
                System.out.println("Result: FILE NOT FOUND");
            }
            // Encoding алдаа гарсан бол шалгахгүй
            else if (content.equals("ERROR: ENCODING ISSUE")) {
                System.out.println("Result: ENCODING ISSUE");
            }
            // Файл олдсон бөгөөд encoding зөв бол expected content-тэй харьцуул
            else if (content.strip().equals(expectedContent.strip())) {
                System.out.println("Result: PASS");
            } else {
                System.out.println("Result: FAIL (Expected: " + expectedContent + ")");
            }

            System.out.println();
        }

        scanner.close();
    }
}
