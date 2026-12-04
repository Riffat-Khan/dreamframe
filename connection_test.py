import psycopg

DATABASE_URL = "postgresql://postgres.nxjfqfbzilzuopkjeupe:Dreamframe%401100@aws-0-ap-southeast-1.pooler.supabase.com:6543/postgres"

try:
    conn = psycopg.connect(DATABASE_URL)

    print("✅ Database connection successful!")

    with conn.cursor() as cursor:
        cursor.execute("SELECT 1;")
        print("Query result:", cursor.fetchone())

    conn.close()

except Exception as e:
    print("❌ Database connection failed:")
    print(e)