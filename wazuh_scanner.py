# FILE-PATHS & SEARCH-KEYWORD :Tell the operating system the exact location to scan without guessing therefore saving on speed and efficiency.
wazuh_logs = "C:/Users/lenovo/Desktop/python.py/SECURITY_SCAN_LOG/wazuh.log"
key_word = "WARNING"

# Context manager that closes once the code block finishes executing,after reading the file to prevent errors if the file fails.
with open(wazuh_logs, "r") as log_file:

    print(f"Initiaization of scanning on : '{wazuh_logs}'...\n")

# unpacks each row into a nested pair distinct tracking pair of values simultaneously 
    for line_number, line in enumerate(log_file, start = 1):

# Look for the specified key_word inside the line in the log collected.
        if key_word in line:

# print and strip in the terminal.
            print(f"MATCH KEY LOCATED IN THE LOG:[{line_number}] {key_word}...\n")
            print(f"[line{line}] {line.strip()}...\n")
            print("succesfully completed the scan 100%")