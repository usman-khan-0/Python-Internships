import re

def extract_emails(input_file, output_file):
    """Extract all email addresses from a text file and save them to another file."""
    try:
        # 1️⃣ Read the input file
        with open(input_file, "r", encoding="utf-8") as file:
            content = file.read()

        # 2️⃣ Correct regex pattern for emails
        emails = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", content)

        # 3️⃣ Remove duplicates
        unique_emails = sorted(set(emails))

        if unique_emails:
            # 4️⃣ Save to output file
            with open(output_file, "w", encoding="utf-8") as file:
                for email in unique_emails:
                    file.write(email + "\n")

            print(f"✅ Extraction complete! {len(unique_emails)} unique emails saved to '{output_file}'.")
        else:
            print("⚠️ No valid email addresses found in the file.")

    except FileNotFoundError:
        print("❌ Input file not found. Please check the file name or path.")
    except Exception as e:
        print("⚠️ An error occurred:", e)


# Run the script
if __name__ == "__main__":
    print("📧 Email Extraction Automation")
    input_path = input("Enter the name of the text file to scan (e.g., data.txt): ")
    output_path = input("Enter the name of the output file (e.g., emails.txt): ")
    extract_emails(input_path, output_path)
