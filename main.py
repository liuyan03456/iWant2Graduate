import numpy
import cv2

# 我要畢業
def sudoku(coverImg):
    print("原圖大小", coverImg.shape)
    print('coverImg')
    print(coverImg)
    n1 = 0
    match n1:
        case 0:
            pass
        case 1:
            pass
        case 2:
            pass
        case 3:
            pass

if __name__ == '__main__':
    # coverImg 位置
    img = cv2.imread('Lenna_gray.jpg', cv2.IMREAD_GRAYSCALE)
    
    # 呼叫 主func
    sudoku(img)