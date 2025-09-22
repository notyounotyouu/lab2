from collections import defaultdict

counts = defaultdict(int)   
list_ips = []
count = 0

LOGFILE = "sample_auth_small.log"  # change filename if needed

def simple_parser(line):
    """
    looks for the substring ' port ' and returns the following port number.
    Returns None if no matching substring found.
    """
    if " from " in line:
        parts = line.split() # splits the line into tokens, seperates by spaces by default
        try:
            anchor = parts.index("from")    # Find the position of the token "port", our anchor
            ip = parts[anchor+1] # the port value will be next token, anchor+1
            list_ips.append(ip)
            return ip.strip()

        except (ValueError, IndexError):
            return None

    return None
if __name__ == "__main__":
    with open(LOGFILE, "r") as f:
        for line in f:
            # Convert to a set to remove duplicates
            simple_parser(line)
            count += 1
    with open("sample_auth_small.log") as f:
        for line in f:
            if "Failed password" in line or "Invalid user" in line:
            # extract ip
                ip = simple_parser(line)
                if ip:
                    counts[ip] += 1

unique_ips = set(list_ips)
sort_list = sorted(unique_ips)
print (f"lines read : {count} ") 
print("  ")
print(f"Unique IPs: {len(sort_list)} ")
print("  ")
print (f"First 10 IPs: {sort_list[:10]}\n")
print(counts)

                
            