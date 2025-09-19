from src.predict import predict_url

def main():
    print("🔎 Phishing Website Detector 🔍")
    while True:
        url = input("\nEnter a URL (or type 'exit' to quit): ")
        if url.lower() == 'exit':
            print("Goodbye!")
            break

        try:
            result = predict_url(url)
            print(f"✅ This URL is: {result}")
        except Exception as e:
            print("❌ Error:", e)

if __name__ == "__main__":
    main()
