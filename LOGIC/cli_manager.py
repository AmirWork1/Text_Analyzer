import argparse
import os
from LOGIC.logic import  print_analysis

def run_cli():
    parser = argparse.ArgumentParser(description="Text Analysis CLI")
    parser.add_argument("path", help="Path to the text file to analyze")
    
    agrs = parser.parse_args()
    
    if os.path.isdir(agrs.path):
        print(f"\n Scanning dir : {agrs.path} \n")
        
        files = os.listdir(agrs.path)
        found_txt = True
        
        for f in files:
            if f.endswith(".txt"):
                print(f"\n Analyzing file : {f} \n")
                print_analysis(os.path.join(agrs.path, f))
    
        if not found_txt:
            print("No .txt files found in the directory.")
    elif os.path.isfile(agrs.path):
        print_analysis(agrs.path)
    else:
        print("Invalid path provided. Please provide a valid file or directory path.")            
    
    
    