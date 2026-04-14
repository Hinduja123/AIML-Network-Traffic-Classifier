import subprocess

def extract_features(pcap_file):
    data = []

    try:
        # Use tshark directly (more stable than pyshark)
        command = [
            "tshark",
            "-r", pcap_file,
            "-T", "fields",
            "-e", "frame.len",
            "-e", "_ws.col.Protocol"
        ]

        result = subprocess.run(command, capture_output=True, text=True)

        lines = result.stdout.split("\n")

        for line in lines:
            parts = line.split("\t")
            if len(parts) < 2:
                continue

            try:
                length = int(parts[0])
                protocol = parts[1]

                if protocol == "TCP":
                    proto_val = 0
                elif protocol == "UDP":
                    proto_val = 1
                else:
                    continue

                # Simple encryption logic
                is_encrypted = 1 if "TLS" in protocol or "SSL" in protocol else 0

                data.append([proto_val, length, is_encrypted])

            except:
                continue

    except Exception as e:
        print("Error:", e)

    return data