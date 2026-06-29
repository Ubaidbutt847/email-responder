from dotenv import load_dotenv
from gmail_reader import get_gmail_service, fetch_unread_emails, create_draft_reply
from classifier import classify_email
from responder import generate_reply

load_dotenv()

def run():
    print("=" * 50)
    print("  AI Email Responder Starting...")
    print("=" * 50)

    print("\n[1/4] Connecting to Gmail...")
    service = get_gmail_service()
    print("      Connected successfully.")

    print("\n[2/4] Fetching unread emails...")
    emails = fetch_unread_emails(service, max_results=5)
    print(f"      Found {len(emails)} unread email(s).")

    if not emails:
        print("\nNo unread emails found. Exiting.")
        return

    print("\n[3/4] Processing emails...\n")
    for i, email in enumerate(emails, 1):
        print(f"  --- Email {i} ---")
        print(f"  From   : {email['from']}")
        print(f"  Subject: {email['subject']}")

        intent = classify_email(email['subject'], email['body'])
        print(f"  Intent : {intent.upper()}")

        reply = generate_reply(
            email['subject'],
            email['body'],
            intent,
            sender=email['from']
        )
        print(f"  Reply  : {reply[:80]}...")

        draft_id = create_draft_reply(
            service,
            thread_id=email['thread_id'],
            to_address=email['from'],
            subject=email['subject'],
            body=reply
        )
        print(f"  Status : Draft saved (ID: {draft_id})\n")

    print("[4/4] Done! Check your Gmail Drafts folder to review and send.\n")

if __name__ == "__main__":
    run()