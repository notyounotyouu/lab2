import re
pattern = r"\d+\.\d+\.\d+\.\d+"
ips = []
with open('auth.log', 'r') as f:
    for line in f:
        found_ips = re.findall(pattern, line)
        for ip in found_ips:
            ips.append(ip)
# Convert to a set to remove duplicates
unique_ips = set(ips)

# Print each unique IP
print("Unique IPs:")
for ip in unique_ips:
        print(ip)
# saving to a file
        with open('unique_ips.txt', 'w') as f:
            for line in unique_ips:
                f.write(line + '\n')
                        
            
            



      