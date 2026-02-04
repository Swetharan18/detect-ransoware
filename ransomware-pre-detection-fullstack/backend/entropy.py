def file_entropy(path):
    try:
        with open(path, 'rb') as file:
            data = file.read(2048)  # Read up to the first 2048 bytes
            if not data:
                return 0  # Return 0 if the file is empty

            # Calculate frequency of each byte value
            frequency = [0] * 256
            for byte in data:
                frequency[byte] += 1

            # Calculate Shannon entropy
            entropy = 0.0
            total_bytes = len(data)
            for count in frequency:
                if count > 0:
                    probability = count / total_bytes
                    entropy -= probability * (probability.bit_length() / 8)  # Convert to bits

            return entropy
    except Exception:
        return 0  # Return 0 on error