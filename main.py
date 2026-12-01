def attendance(attended, total):
    percentage = attended / total * 100

    if percentage >= 75:
        status = "Eligible"
    else:
        status = "Not Eligible"

    return percentage, status

name = "Adarsh"
total = 20
attended = 15

p, s = attendance(attended, total)

print("Name:", name)
print("Attendance:", p, "%")
print("Status:", s)
print('hiiiiiiiiii')
