import qrcode

# 生成VR全景二维码
qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=5
)

# VR链接
vr_url = 'http://localhost:9000/720实景VRindex.html'
qr.add_data(vr_url)
qr.make(fit=True)

# 生成图片
img = qr.make_image(fill_color='black', back_color='white')
img.save('E:\\桌面\\新建文件夹\\vr_qrcode.png')

print('✅ VR全景二维码已生成！')
print(f'📍 文件位置：E:\\桌面\\新建文件夹\\vr_qrcode.png')
print(f'🔗 链接地址：{vr_url}')
