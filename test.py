import mysql.connector
from connection import db_config2


def test_txns():
    try:
        # Connect to the database
        conn = mysql.connector.connect(**db_config2)
        cursor = conn.cursor()

        # Copy failed transactions from the last 30 seconds
        insert_query = """
            INSERT IGNORE INTO gtb_testing_bundle_request_logs
            SELECT *
            FROM gtb_bundle_request_logs
            WHERE completed_txn_status = 200
              AND time_in BETWEEN ADDTIME(TIMESTAMP(CURTIME()), '00:59:30') AND ADDTIME(TIMESTAMP(CURTIME()), '00:59:59')
        """

        cursor.execute(insert_query)
        conn.commit()

        inserted_count = cursor.rowcount
        return f" {inserted_count} failed bundle transactions archived (last 30 seconds)."

    except mysql.connector.Error as err:
        return f"   Database error: {err}"

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


if __name__ == "__main__":
    result = test_txns()
    print(result)
