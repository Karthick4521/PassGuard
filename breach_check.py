
import hashlib
import requests


def check_breach(password):
    # Generate SHA-1 hash
    sha1_hash = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()

    # Split hash into prefix and suffix
    prefix = sha1_hash[:5]
    suffix = sha1_hash[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Search for matching hash suffix
        for line in response.text.splitlines():
            hash_suffix, count = line.split(":")
            
            if hash_suffix == suffix:
                return int(count)

        return 0

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")
        return None

    except requests.exceptions.RequestException:
        print("Unable to connect. Check your internet connection.")
        return None


if __name__ == "__main__":
    password = input("Enter a sample password: ")

    result = check_breach(password)

    if result is not None:
        if result > 0:
            print(f"Warning: Found in {result} known breaches!")
        else:
            print("Good news! No breach found.")
