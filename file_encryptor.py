from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64
import os
import time

class FileEncryptor:
    def __init__(self, password):
        self.kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=b"secure_file_salt",
            iterations=100000,
        )
        self.key = base64.urlsafe_b64encode(self.kdf.derive(password.encode()))
        self.fernet = Fernet(self.key)
        self.encrypted_count = 0
        self.decrypted_count = 0
    
    def check_password_strength(self, password):
        score = 0
        if len(password) >= 8: score += 1
        if any(c.islower() for c in password): score += 1
        if any(c.isupper() for c in password): score += 1  
        if any(c.isdigit() for c in password): score += 1
        if any(c in "!@#$%^&*" for c in password): score += 1
        
        strength_levels = ["Very Weak", "Weak", "Fair", "Good", "Strong", "Very Strong"]
        return strength_levels[score]
    
    def encrypt_file(self, input_path, output_path=None):
        try:
            if not os.path.exists(input_path):
                raise FileNotFoundError(f"File not found: {input_path}")
            
            file_size = os.path.getsize(input_path)
            print(f"📊 File size: {file_size:,} bytes")
            print("🔄 Encrypting...", end="", flush=True)
            
            if output_path is None:
                output_path = input_path + ".encrypted"
            
            with open(input_path, 'rb') as f:
                file_data = f.read()
            
            encrypted_data = self.fernet.encrypt(file_data)
            
            with open(output_path, 'wb') as f:
                f.write(encrypted_data)
            
            time.sleep(0.5)
            print("✅ Done!")
            print(f"🔒 File encrypted: {output_path}")
            
            self.encrypted_count += 1
            return output_path
            
        except Exception as e:
            print(f"❌ Encryption failed: {e}")
            return None

    def decrypt_file(self, input_path, output_path=None):
        try:
            if not os.path.exists(input_path):
                raise FileNotFoundError(f"File not found: {input_path}")
            
            if not input_path.endswith('.encrypted'):
                print("⚠️  Warning: This doesn't look like an encrypted file!")
                confirm = input("Continue anyway? (y/n): ")
                if confirm.lower() != 'y':
                    return None
            
            file_size = os.path.getsize(input_path)
            print(f"📊 File size: {file_size:,} bytes")
            print("🔄 Decrypting...", end="", flush=True)
            
            if output_path is None:
                output_path = input_path.replace(".encrypted", ".decrypted")
            
            with open(input_path, 'rb') as f:
                encrypted_data = f.read()
            
            decrypted_data = self.fernet.decrypt(encrypted_data)
            
            with open(output_path, 'wb') as f:
                f.write(decrypted_data)
            
            time.sleep(0.5)
            print("✅ Done!")
            print(f"🔓 File decrypted: {output_path}")
            
            self.decrypted_count += 1
            return output_path
            
        except Exception as e:
            print(f"❌ Decryption failed: {e}")
            return None

def main():
    print("🛡️  PROFESSIONAL FILE ENCRYPTOR")
    print("=" * 50)
    
    password = input("Enter encryption password: ")
    encryptor = FileEncryptor(password)
    
    print("\n1. Encrypt a file")
    print("2. Decrypt a file")
    choice = input("Choose option (1/2): ")
    
    if choice == "1":
        file_path = input("Enter file path to encrypt: ")
        encryptor.encrypt_file(file_path)
    elif choice == "2":
        file_path = input("Enter file path to decrypt: ")
        encryptor.decrypt_file(file_path)
    else:
        print("❌ Invalid choice!")

if __name__ == "__main__":
    main()
