import sys
sys.argv = ['x']
exec(open('add_refs.py').read().split("liang = ")[0])   # reuse add()
LEEKIM = 'Lee, S., & Kim, J. (2024). A study on visual attention to center positions in K-pop idol groups: With a focus on the third-generation idol group BTS [아이돌그룹 안무의 센터 포지션에 대한 시각적 주의 연구: 3세대 아이돌그룹 방탄소년단을 중심으로]. *Journal of Korea Institute of Product Culture Design* [상품문화디자인학연구], (77), 129–146. https://doi.org/10.18555/kicpd.2024.77.011'
VDC = 'Van der Cruyssen, I., Ben-Shakhar, G., Pertzov, Y., Guy, N., Cabooter, Q., Gunschera, L. J., & Verschuere, B. (2024). The validation of online webcam-based eye-tracking: The replication of the cascade effect, the novelty preference, and the visual world paradigm. *Behavior Research Methods, 56*(5), 4836–4849. https://doi.org/10.3758/s13428-023-02221-2'
SLIM = 'Slim, M. S., Kandel, M., Yacovone, A., & Snedeker, J. (2024). Webcams as windows to the mind? A direct comparison between in-lab and web-based eye-tracking methods. *Open Mind, 8*, 1369–1424. https://doi.org/10.1162/opmi_a_00171'
TAT05 = 'Tatler, B. W., Baddeley, R. J., & Gilchrist, I. D. (2005). Visual correlates of fixation selection: Effects of scale and time. *Vision Research, 45*, 643–659.'
TAT07 = 'Tatler, B. W. (2007). The central fixation bias in scene viewing: Selecting an optimal viewing position independently of motor biases and image feature distributions. *Journal of Vision, 7*(14), 4. https://doi.org/10.1167/7.14.4'
DORR = 'Dorr, M., Martinetz, T., Gegenfurtner, K. R., & Barth, E. (2010). Variability of eye movements when viewing dynamic natural scenes. *Journal of Vision, 10*(10), 28. https://doi.org/10.1167/10.10.28'
BYL = 'Bylinskii, Z., Judd, T., Oliva, A., Torralba, A., & Durand, F. (2019). What do different evaluation metrics tell us about saliency models? *IEEE Transactions on Pattern Analysis and Machine Intelligence, 41*(3), 740–757. https://doi.org/10.1109/TPAMI.2018.2815601'
if __name__ == '__main__':
    add('ch3_new.txt', [LEEKIM, VDC, SLIM, TAT05, TAT07, DORR, BYL])
