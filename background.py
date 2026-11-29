from withoutbg import WithoutBG
lionel = WithouBG.opensource()
result = lionel.remove_background("lionel.jpg")
save=str(input("The name to save your image"))
result.save(save)