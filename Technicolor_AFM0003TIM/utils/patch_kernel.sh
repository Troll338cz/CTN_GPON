# Unpack LZMA stream from uImage to vmlinux.bin
python3 unlzma_uImage.py uImage.img
# Apply 2.5G patch to vmlinux.bin - Only for V1_7_8_220201, number is default LAN_SDS_MODE
# If you keep stock rootfs you can specify 6 here to get permanent 2.5G, with patched rootfs set 1
python3 mkpatch.py 1
# Repack vmlinux.patched to uImage, specify original file as template and output file
python3 repack_uImage.py uImage.img uImage.patched
# Image install instructions are on hack-gpon page.
