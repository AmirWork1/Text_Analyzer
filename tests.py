import unittest
import os
from LOGIC.logic import *
from text_analyzer import run_cli
class TestTextAnalyzer(unittest.TestCase):
    
    def test_count_words(self):
        self.assertEqual(count_words("Hello world! This is a test."), 6)
        self.assertEqual(count_words("  "), 0)
        self.assertEqual(count_words("One-word"), 1)
        self.assertEqual(count_words("one\ntwo\tthree"), 3)
    
    def test_count_sentences(self):
        text = "Hello world! This is a test. How are you?"
        self.assertEqual(count_sentences(text), 3)
        self.assertEqual(count_sentences("..."), 0)
    def test_count_paragraphs(self):
        
        text = "Hello world!\n\nThis is a test.\n\nHow are you?"
        self.assertEqual(count_paragraphs(text), 3) 
        
    def test_count_characters(self):
        text = "Hello world!"
        self.assertEqual(count_characters(text), 12)    
    def test_count_characters_no_spaces(self):
        text = "Hello world!"
        self.assertEqual(count_characters_no_spaces(text), 11)
    def test_time_to_read(self):    

        text = "Hello world! This is a test."
        self.assertAlmostEqual(time_to_read(text), 0.03)  # 6 words / 200 wpm = 0.03 minutes    
  
  
  
    # def test_text_analysis(self):
    #     # יצירת קובץ טקסט זמני לניתוח
    #     with open("temp_test.txt", "w") as f:
    #         f.write("Hello world! This is a test.\n\nHow are you?")
        
    #     analysis = text_analysis("temp_test.txt")
        
    #     self.assertEqual(analysis["word_count"], 6)
    #     self.assertEqual(analysis["sentence_count"], 3)
    #     self.assertEqual(analysis["paragraph_count"], 2)
    #     self.assertEqual(analysis["character_count"], 38)
    #     self.assertEqual(analysis["character_count_no_spaces"], 32)
    #     self.assertAlmostEqual(analysis["time_to_read_minutes"], 0.03)  # 6 words / 200 wpm = 0.03 minutes
        
        # ניקוי הקובץ הזמני
        os.remove("temp_test.txt")
if __name__ == "__main__":
    unittest.main()



