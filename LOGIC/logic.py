
"""
    פונקציה שמקבלת את הקובץ ומחזירה מחרוזת
    """
def read_file(file_path):
    try:
        with open(file_path, 'r') as file:
            return file.read()
    except FileNotFoundError:
        print("File not found.")
        return ""
    except Exception as e:
        print(f"An error occurred: {e}")
        return ""

# דוגמה לשימוש בפונקציה
text = read_file("sample.txt")
# print(text)


def count_words(text):
    words = text.split()
    return len(words)

def count_sentences(text):
    temo_txt = text.replace('!', '.').replace('?', '.')
    sentences = temo_txt.split('.')
    return len([s for s in sentences if s.strip()])

def count_paragraphs(text):
    paragraphs = text.split('\n\n')
    return len(paragraphs)
# מחזיר את כמותהתווים כולל רווח
def count_characters(text):
    return len(text) 
# מחזיר את כמות התווים ללא רווח   
def count_characters_no_spaces(text):
    return len(text.replace(" ", ""))
# מחיר מהיות קריאה בערך
def time_to_read(text, words_per_minute=200):
    word_count = count_words(text)
    return word_count / words_per_minute

def text_analysis(file_path):
    text = read_file(file_path)
    if not text:
        return "No text to analyze."    
    analysis = {
        "word_count": count_words(text),
        "sentence_count": count_sentences(text),
        "paragraph_count": count_paragraphs(text),
        "character_count": count_characters(text),
        "character_count_no_spaces": count_characters_no_spaces(text),
        "time_to_read_minutes": time_to_read(text),
        "most_common_words": get_most_common_words(text)
    }
    # print("Text Analysis:")
    # print(analysis)
    return analysis  

def get_most_common_words(text, n=5):
    text = text.lower()
    # ניקוי של סימני פיסוק
    for char in '.,!?;:"()[]{}<>':
        text = text.replace(char, '')
        
    word = text.split()
    word_freq = {}
    
    for w in word:
        if w in word_freq:
            word_freq[w] += 1
            
        else:
            word_freq[w] = 1
                
    sorted_words = sorted(word_freq.items(), key=lambda item: item[1], reverse=True)
    return sorted_words[:n]


def print_analysis(text):
    analysis = text_analysis(text)
    print("===============================================================================")
    print("Text Analysis:")
    print(f"Word Count: {analysis['word_count']}")
    print(f"Sentence Count: {analysis['sentence_count']}")      
    print(f"Paragraph Count: {analysis['paragraph_count']}")
    print(f"Character Count: {analysis['character_count']}")
    print(f"Character Count (No Spaces): {analysis['character_count_no_spaces']}")
    print(f"Estimated Time to Read (minutes): {analysis['time_to_read_minutes']:.2f}")
    print("Most Common Words:") 
    for word, freq in analysis['most_common_words']:
        print(f"{word}: {freq}")

    print("===============================================================================")            


