#!/usr/bin/env python3
"""
ProjectRobot2 - salted SHA-256 protection for recognised face IDs.

The micro:bit + K210 robot recognises a face and shows its ID (0, 1 or 2).
This program hashes each ID with a random salt and stores only the salt and
the digest. Verification recomputes the digest; changing one character in the
stored hash makes the check fail.

Usage:
    python face_hash.py --demo
    python face_hash.py --enroll 0 1 2
    python face_hash.py --verify 1
    python face_hash.py --list
    python face_hash.py --tamper 2
    python face_hash.py --serial COM3

--serial needs pyserial and a robot that prints its face ID over USB serial.
"""

import argparse
import hashlib
import json
import os
import sys
from datetime import datetime, timezone

DB_PATH = "face_db.json"


def load_db(path=DB_PATH):
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_db(db, path=DB_PATH):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(db, f, indent=2)


def digest(face_id, salt_hex):
    salt = bytes.fromhex(salt_hex)
    return hashlib.sha256(salt + str(face_id).encode()).hexdigest()


def enroll(db, face_id):
    salt = os.urandom(16)
    record = {
        "salt": salt.hex(),
        "hash": digest(face_id, salt.hex()),
        "created": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    db[str(face_id)] = record
    return record


def verify(db, face_id):
    record = db.get(str(face_id))
    if not record:
        return False
    return record["hash"] == digest(face_id, record["salt"])


def show_record(face_id, record):
    print(f"face {face_id}  salt {record['salt'][:16]}...  hash {record['hash']}")


def demo(db_path):
    print("ProjectRobot2 - face ID protection (salted SHA-256)")
    print("=" * 62)

    db = {}
    print("Enrolling face IDs 0, 1, 2")
    for fid in (0, 1, 2):
        record = enroll(db, fid)
        show_record(fid, record)
    save_db(db, db_path)

    print()
    print("Verification")
    for fid in (0, 1, 2):
        print(f"face {fid}  {'PASS' if verify(db, fid) else 'FAIL'}")

    print()
    print("Tamper test (change one character of the stored hash for face 2)")
    original = db["2"]["hash"]
    db["2"]["hash"] = original[:-1] + ("0" if original[-1] != "0" else "1")
    print(f"changed: {original[-8:]} -> {db['2']['hash'][-8:]}")
    print(f"verify face 2 after change: {'PASS' if verify(db, 2) else 'FAIL'}")
    db["2"]["hash"] = original
    print(f"after restore: {'PASS' if verify(db, 2) else 'FAIL'}")

    save_db(db, db_path)
    print()
    print(f"Records saved to {db_path}")
    print("Only the salt and the digest are stored - no face image.")


def serial_mode(port, db_path):
    try:
        import serial
    except ImportError:
        print("pyserial is not installed. Run: pip install pyserial")
        return 1

    db = load_db(db_path)
    last = None
    print(f"Reading face IDs from {port} (Ctrl+C to stop)")
    try:
        with serial.Serial(port, 115200, timeout=1) as ser:
            while True:
                line = ser.readline().decode("ascii", "ignore").strip()
                if not line:
                    continue
                try:
                    fid = int(line)
                except ValueError:
                    continue
                if fid == last:
                    continue
                last = fid
                if str(fid) in db:
                    print(f"face {fid}  verify {'PASS' if verify(db, fid) else 'FAIL'}")
                else:
                    record = enroll(db, fid)
                    save_db(db, db_path)
                    print(f"face {fid}  NEW  enrolled")
                    show_record(fid, record)
    except KeyboardInterrupt:
        print("Stopped.")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Salted SHA-256 protection for face IDs")
    parser.add_argument("--demo", action="store_true", help="run the full demonstration")
    parser.add_argument("--enroll", nargs="+", type=int, help="enroll one or more face IDs")
    parser.add_argument("--verify", type=int, help="verify one face ID")
    parser.add_argument("--list", action="store_true", help="list stored records")
    parser.add_argument("--tamper", type=int, help="change one character, verify, then restore")
    parser.add_argument("--serial", metavar="PORT", help="read face IDs from a serial port")
    parser.add_argument("--db", default=DB_PATH, help="path to the JSON record file")
    args = parser.parse_args()

    if args.demo:
        demo(args.db)
        return
    if args.serial:
        sys.exit(serial_mode(args.serial, args.db))

    db = load_db(args.db)
    if args.enroll:
        for fid in args.enroll:
            record = enroll(db, fid)
            save_db(db, args.db)
            show_record(fid, record)
        return
    if args.verify is not None:
        print(f"face {args.verify}  {'PASS' if verify(db, args.verify) else 'FAIL'}")
        return
    if args.list:
        if not db:
            print("No records.")
        for fid in sorted(db, key=int):
            show_record(fid, db[fid])
        return
    if args.tamper is not None:
        fid = args.tamper
        record = db.get(str(fid))
        if not record:
            print(f"face {fid} is not enrolled")
            return
        original = record["hash"]
        record["hash"] = original[:-1] + ("0" if original[-1] != "0" else "1")
        print(f"verify face {fid} after change: {'PASS' if verify(db, fid) else 'FAIL'}")
        record["hash"] = original
        save_db(db, args.db)
        print("record restored")
        return
    parser.print_help()


if __name__ == "__main__":
    main()
