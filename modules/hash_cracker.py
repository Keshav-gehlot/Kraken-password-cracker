import hashlib

def crack_hash(hash_value, hash_type, wordlist_path, output_log):
    output_log.insert('end', f"[INFO] Starting hash cracking for {hash_type} hash: {hash_value}\n")
    output_log.see('end')

    try:
        with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                word = line.strip()
                if not word:
                    continue

                if hash_type == 'sha256':
                    hashed_word = hashlib.sha256(word.encode()).hexdigest()
                elif hash_type == 'md5':
                    hashed_word = hashlib.md5(word.encode()).hexdigest()
                elif hash_type == 'sha512':
                    hashed_word = hashlib.sha512(word.encode()).hexdigest()
                else:
                    output_log.insert('end', f"[ERROR] Unsupported hash type: {hash_type}\n")
                    output_log.see('end')
                    return None

                if hashed_word == hash_value:
                    output_log.insert('end', f"[SUCCESS] Hash cracked! Original word: {word}\n")
                    output_log.see('end')
                    return word
        output_log.insert('end', "[INFO] Wordlist exhausted. Hash not found.\n")
        output_log.see('end')
        return None
    except FileNotFoundError:
        output_log.insert('end', f"[ERROR] Wordlist file not found: {wordlist_path}\n")
        output_log.see('end')
        return None
    except Exception as e:
        output_log.insert('end', f"[ERROR] An error occurred: {e}\n")
        output_log.see('end')
        return None
