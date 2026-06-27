import hashlib

def calculate_hash(filename):
    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()

filename = input("Enter file name: ")

original_hash = calculate_hash(filename)

print("\nOriginal Hash:")
print(original_hash)

input("\nModify the file if needed and press Enter...")

new_hash = calculate_hash(filename)

print("\nNew Hash:")
print(new_hash)

if original_hash == new_hash:
    print("\nFile Integrity Maintained")
else:
    print("\nWARNING: File Modified")