def time(seconds):
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"
for value in [1000, 0, 59, 3600, 86399, 45296]:
    print(value," ",time(value))