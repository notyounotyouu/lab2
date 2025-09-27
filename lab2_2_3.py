from collections import defaultdict
import time

start = time.time()
# run counting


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

def top_n(counts, n=5):
    return sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:n]

top_attack = top_n(counts,5)
unique_ips = set(list_ips)
sort_list = sorted(unique_ips)
gg = 1
print (f"top 5 IPs:")
with open('failed_counts.txt', 'w') as f: 
    for x , y in top_attack:
        print (f"{gg}.{x} - {y}")
        line = (f"{gg}.{x} - {y}\n")
        gg += 1
        f.write(line)

end = time.time()
print("Wrote failed_counts.txt")
print("Elapsed:", round(end-start,4) ,"seconds")

                
            