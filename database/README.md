# Database Documentation

## Overview

This directory contains the SQLite database and initialization scripts for the Firewall Log Monitoring System.

## Database Structure

### Table: `firewall_logs`

| Column | Type | Description | Constraints |
|--------|------|-------------|-------------|
| id | INTEGER | Primary key | PRIMARY KEY, AUTO INCREMENT |
| timestamp | DATETIME | Log entry timestamp | NOT NULL, INDEXED, DEFAULT NOW |
| source_ip | VARCHAR | Source IP address | NOT NULL, INDEXED |
| destination_ip | VARCHAR | Destination IP address | NOT NULL |
| source_port | INTEGER | Source port number | NOT NULL, 0-65535 |
| destination_port | INTEGER | Destination port number | NOT NULL, 0-65535 |
| protocol | ENUM | Network protocol | NOT NULL (TCP/UDP/ICMP) |
| action | ENUM | Firewall action | NOT NULL, INDEXED (ALLOW/DENY/DROP) |
| packet_size | INTEGER | Packet size in bytes | NOT NULL, > 0 |
| interface | VARCHAR | Network interface | NOT NULL |
| rule_id | VARCHAR | Firewall rule ID | NULLABLE |
| severity | ENUM | Log severity level | NOT NULL, INDEXED (LOW/MEDIUM/HIGH/CRITICAL) |
| is_processed | BOOLEAN | Processing status | NOT NULL, INDEXED, DEFAULT FALSE |
| notes | TEXT | Additional notes | NULLABLE |

### Indexes

- `ix_firewall_logs_timestamp` - For time-based queries
- `ix_firewall_logs_source_ip` - For source IP filtering
- `ix_firewall_logs_action` - For action filtering
- `ix_firewall_logs_severity` - For severity filtering
- `ix_firewall_logs_is_processed` - For processing status filtering

## Initialization

### Running the Initialization Script

```bash
cd database
python init_db.py
```

This script will:
1. Create the `firewall_logs.db` SQLite database file
2. Create all necessary tables
3. Generate 50 sample firewall log entries
4. Display statistics about the created data

### Sample Data

The initialization script generates realistic sample data with:
- Random timestamps from the last 7 days
- Variety of source and destination IP addresses
- Common port numbers (80, 443, 22, etc.)
- Mix of TCP, UDP, and ICMP protocols
- Different firewall actions (ALLOW, DENY, DROP)
- Various severity levels
- 30% processed, 70% unprocessed logs
- 20% with additional notes

## Database File

- **Filename**: `firewall_logs.db`
- **Location**: `/database/firewall_logs.db`
- **Type**: SQLite 3
- **Ignored by git**: Yes (see `.gitignore`)

## Accessing the Database

### Via Backend API

The backend FastAPI application provides RESTful endpoints to interact with the database:
- `GET /api/v1/logs/` - List logs with pagination and filtering
- `GET /api/v1/logs/{id}` - Get single log
- `POST /api/v1/logs/` - Create new log
- `PATCH /api/v1/logs/{id}` - Update log
- `DELETE /api/v1/logs/{id}` - Delete log

### Via SQLite CLI

```bash
# Open database
sqlite3 database/firewall_logs.db

# View all logs
SELECT * FROM firewall_logs;

# Count logs by action
SELECT action, COUNT(*) FROM firewall_logs GROUP BY action;

# View unprocessed logs
SELECT * FROM firewall_logs WHERE is_processed = 0;
```

## Maintenance

### Backup Database

```bash
cp database/firewall_logs.db database/firewall_logs_backup_$(date +%Y%m%d).db
```

### Reset Database

To reset the database and regenerate sample data:

```bash
rm database/firewall_logs.db
python database/init_db.py
```

## Notes

- The database file is automatically created when the backend starts if it doesn't exist
- Sample data is only generated when running `init_db.py` manually
- All timestamps are stored in UTC
- Database files (*.db) are excluded from version control
