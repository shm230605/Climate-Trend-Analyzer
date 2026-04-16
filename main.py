from src.preprocessing import process

def main():
    df = process()
    print("✅ Dataset processed successfully")
    print(df.head())
    print(df.columns)

if __name__ == "__main__":
    main()