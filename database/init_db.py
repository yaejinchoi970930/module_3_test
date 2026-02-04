import sys
import os
from datetime import datetime, timedelta
import random

# Add parent directory to path to import backend modules
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker
from database import Base
from models import FirewallLog, ActionEnum, ProtocolEnum, SeverityEnum

# Database configuration
DATABASE_PATH = os.path.join(os.path.dirname(__file__), '..', 'database', 'firewall_logs.db')
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

# Sample data pools
SAMPLE_SOURCE_IPS = [
    "192.168.1.10", "192.168.1.20", "192.168.1.30", "192.168.1.100",
    "10.0.0.15", "10.0.0.25", "10.0.0.50", "172.16.0.10",
    "203.0.113.50", "198.51.100.25"
]

SAMPLE_DEST_IPS = [
    "8.8.8.8", "1.1.1.1", "192.168.1.1", "10.0.0.1",
    "172.217.14.206", "151.101.1.140", "13.107.42.14",
    "192.168.1.254", "10.0.0.254"
]

COMMON_PORTS = [80, 443, 22, 21, 25, 53, 3306, 5432, 8080, 8443]
PROTOCOLS = [ProtocolEnum.TCP, ProtocolEnum.UDP, ProtocolEnum.ICMP]
ACTIONS = [ActionEnum.ALLOW, ActionEnum.DENY, ActionEnum.DROP]
SEVERITIES = [SeverityEnum.LOW, SeverityEnum.MEDIUM, SeverityEnum.HIGH, SeverityEnum.CRITICAL]
INTERFACES = ["eth0", "eth1", "wlan0", "tun0"]


def create_sample_logs(session, count=50):
    """
    Generate and insert sample firewall log entries.
    """
    print(f"Generating {count} sample firewall logs...")

    # Check if data already exists
    existing_count = session.query(func.count(FirewallLog.id)).scalar()
    if existing_count > 0:
        print(f"Database already contains {existing_count} logs.")
        user_input = input("Do you want to add more sample data? (y/n): ")
        if user_input.lower() != 'y':
            print("Skipping data generation.")
            return

    logs_created = 0
    start_time = datetime.now() - timedelta(days=7)

    for i in range(count):
        # Generate random timestamp within last 7 days
        random_seconds = random.randint(0, 7 * 24 * 60 * 60)
        timestamp = start_time + timedelta(seconds=random_seconds)

        # Randomly select IPs and ports
        source_ip = random.choice(SAMPLE_SOURCE_IPS)
        destination_ip = random.choice(SAMPLE_DEST_IPS)
        source_port = random.randint(1024, 65535)
        destination_port = random.choice(COMMON_PORTS)

        # Randomly select protocol, action, severity
        protocol = random.choice(PROTOCOLS)
        action = random.choice(ACTIONS)
        severity = random.choice(SEVERITIES)

        # Generate packet size (64-1500 bytes typical)
        packet_size = random.randint(64, 1500)

        # Random interface
        interface = random.choice(INTERFACES)

        # 30% chance of having a rule_id
        rule_id = f"RULE-{random.randint(1000, 9999)}" if random.random() < 0.3 else None

        # 30% processed, 70% unprocessed
        is_processed = random.random() < 0.3

        # 20% chance of having notes
        notes = None
        if random.random() < 0.2:
            note_templates = [
                "Suspicious activity detected",
                "Normal traffic pattern",
                "Port scan attempt",
                "Repeated connection attempts",
                "Whitelisted source",
                "Blacklisted destination"
            ]
            notes = random.choice(note_templates)

        # Create log entry
        log = FirewallLog(
            timestamp=timestamp,
            source_ip=source_ip,
            destination_ip=destination_ip,
            source_port=source_port,
            destination_port=destination_port,
            protocol=protocol,
            action=action,
            packet_size=packet_size,
            interface=interface,
            rule_id=rule_id,
            severity=severity,
            is_processed=is_processed,
            notes=notes
        )

        session.add(log)
        logs_created += 1

        # Commit in batches of 10
        if (i + 1) % 10 == 0:
            session.commit()
            print(f"  Created {i + 1}/{count} logs...")

    # Final commit
    session.commit()
    print(f"Successfully created {logs_created} firewall log entries!")

    # Display statistics
    print("\n=== Database Statistics ===")
    total = session.query(func.count(FirewallLog.id)).scalar()
    print(f"Total logs: {total}")

    for action in ACTIONS:
        count = session.query(func.count(FirewallLog.id)).filter(FirewallLog.action == action).scalar()
        print(f"  {action.value}: {count}")

    print(f"\nProcessed: {session.query(func.count(FirewallLog.id)).filter(FirewallLog.is_processed == True).scalar()}")
    print(f"Unprocessed: {session.query(func.count(FirewallLog.id)).filter(FirewallLog.is_processed == False).scalar()}")


def init_database():
    """
    Initialize the database and create sample data.
    """
    print("Initializing firewall logs database...")
    print(f"Database path: {DATABASE_PATH}")

    # Create engine and session
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    # Create all tables
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully!")

    # Create session and add sample data
    session = SessionLocal()
    try:
        create_sample_logs(session, count=50)
    except Exception as e:
        print(f"Error creating sample data: {e}")
        session.rollback()
    finally:
        session.close()

    print("\nDatabase initialization complete!")


if __name__ == "__main__":
    init_database()
