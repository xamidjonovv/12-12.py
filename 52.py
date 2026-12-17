# # # sonlar = [2,12,2,32,43,2,4,5,7,6,5,2,3,6,9,2,3,45,67,87,2,2,2,2,22]
# # # print(" 3 soni ro'yxatda", sonlar.count(3), "marta uchraydi")

# # raqam = int(input("Raqam kiriting: "))
# # b = 4
# # p = b*raqam
# # print()


# import math

# PI = 3.14

# a = float(input("Begin1. Kvadrat tomoni a: "))
# print("P =", 4 * a)

# a = float(input("Begin2. Kvadrat tomoni a: "))
# print("S =", a ** 2)

# a = float(input("Begin3. To'rtburchak tomoni a: "))
# b = float(input("Begin3. To'rtburchak tomoni b: "))
# print("S =", a * b)
# print("P =", 2 * (a + b))

# d = float(input("Begin4. Aylana diametri d: "))
# print("L =", PI * d)

# a = float(input("Begin5. Kub tomoni a: "))
# print("V =", a ** 3)
# print("S =", 6 * a ** 2)

# a = float(input("Begin6. Parallelepiped a: "))
# b = float(input("Begin6. Parallelepiped b: "))
# c = float(input("Begin6. Parallelepiped c: "))
# print("V =", a * b * c)
# print("S =", 2 * (a * b + b * c + a * c))

# R = float(input("Begin7. Doira radiusi R: "))
# print("L =", 2 * PI * R)
# print("S =", PI * R ** 2)

# a = float(input("Begin8. a: "))
# b = float(input("Begin8. b: "))
# print("O'rta arifmetik =", (a + b) / 2)

# R1 = float(input("Begin13. R1: "))
# R2 = float(input("Begin13. R2 (R1 > R2): "))
# S1 = PI * R1 ** 2
# S2 = PI * R2 ** 2
# S3 = S1 - S2
# print("S1 =", S1)
# print("S2 =", S2)
# print("S3 =", S3)

# TF = float(input("Begin32. Temperatura (Farengeyt) TF: "))
# TC = (TF - 32) * 5 / 9
# print("TC =", TC)













# students = ["nike", "adidas", "puma", "dior", "gucci"]
# for student in students:
#     print(student)


# for i in range(10,25):
#     print(i)


# for i in range(50, 100):
#     print(i)

# for i in range(12, 5, 18, 47, 62):
#     print(i)



# pip install voicelab-sdk


# import os

# from voicelab import VoiceLab

# client = VoiceLab(api_key=os.environ["VOICELAB_API_KEY"])

# speech = client.tts.synthesize(
#     text="Hello from VoiceLab.",
#     language="en",
#     voice_id="voice_01J9NEUTRAL0000000000000001",
# )

# with open("speech.wav", "wb") as audio_file:
#     audio_file.write(speech.audio)




# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# for num in numbers:
#     if num % 2 == 0:
#         print(f"{num} juft son")
#     else:
#         print(f"{num} toq son")



# yoshlar =[12,8,9,11,15,10,13,12,14,9,11,8]
# if yoshlar:
#     for yosh in yoshlar:
#         if yosh < 12:
#             print(f"{yosh} Kids")
#         elif yosh < 15:
            # print(f"{yosh} Teens")




# x = int(input("Bitta raqam kiriting: "))
# juft_sonlar = []
# for i in range(1, x + 1):
#     if i % 2 == 0:
#         juft_sonlar.append(i)
#         if len(juft_sonlar) == 3:
#             break
# print(juft_sonlar)





















# son =int(input("Bitta raqam kiriting: "))
# while son > 0:
#     print(son)
#     son -= 1
# print("0")



# parol = input("Parolni kiriting: ")
# while parol != "123":
#     print("Parol xato, qayta urinib ko'ring.")
#     parol = input("Parolni kiriting: ")
#     print("Parol to'g'ri, xush kelibsiz!")


misol = int(input("random: "))
print(misol)
