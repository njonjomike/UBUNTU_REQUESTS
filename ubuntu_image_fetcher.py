import os
import requests
from urllib.parse import urlparse

def fetch_image(url):
    try:
        os.makedirs("Fetched_Images", exist_ok=True)

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/119.0.0.0 Safari/537.36"
        }

        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        if "image" not in response.headers.get("Content-Type", ""):
            print("✗ This URL does not point to an image. Skipping...")
            return None

        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        if os.path.exists(filepath):
            print(f"⚠ Skipping: '{filename}' already exists.")
            return None

        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        return filename

    except requests.exceptions.HTTPError as e:
        print(f"✗ HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print("✗ Connection Error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("✗ Request timed out. Try again later.")
    except requests.exceptions.RequestException as e:
        print(f"✗ Request failed: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

    return None


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Enter one or more image URLs (separated by spaces): ").split()

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched. 🌍")


if __name__ == "__main__":
    main()
