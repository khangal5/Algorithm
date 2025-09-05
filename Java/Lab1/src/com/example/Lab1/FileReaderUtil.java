package com.example.Lab1;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

public class FileReaderUtil {
    public static String readTextFile(String filename) {
        try {
            return Files.readString(Path.of(filename));
        } catch (java.nio.file.NoSuchFileException e) {
            return "ERROR: FILE NOT FOUND";
        } catch (java.nio.charset.MalformedInputException e) {
            return "ERROR: ENCODING ISSUE";
        } catch (java.nio.file.AccessDeniedException e) {
            return "ERROR: PERMISSION DENIED";
        } catch (IOException e) {
            return "ERROR: " + e.getMessage();
        }
    }
}
