
# PID Control

## 1. 핵심 개념

### PID Controller
- P: 실제와 목표의 오차값
- I: 누적 오차 적분값
- D: 변화의 방향 미분값

### Performance Metrics
- Overshoot: 목표값보다 실제 값이 튀는 현상
- Rise Time: 
- Settling Time: 목표값에 도달하기까지 걸리는 시간
- Steady-State Error: 어느 정도 안정된 후의 에러

### Disturbance
- 외란이란? 외부에서의 통제되지 않는 방해 요소 ex) 바람
- I 제어가 외란 대응에 효과적인 이유: 누적 오차를 제거하기 때문에, P 제어처럼 단순히 목표 높이에 도달했다고 해서 제어를 멈추지 않음

## 3. 실패 사례

- Oscillation: 진동이 계속 반복됨. Kp 또는 Ki가 큼.
- Sluggish Response: 응답이 너무 느림. Kp가 작고 Kd가 큼.
- Integral Windup: I 제어기가 계속 오차를 누적하여 큰 힘이 발생. 적분값을 제한함.
- Noise Amplification: D 항에 Low-Pass Filter를 적용하여 과도한 노이즈를 제거.

## 4. 핵심 질문

1. 왜 PID의 세 가지 제어 항이 필요한가?
   - 

2. PID 파라미터는 어떤 순서로 튜닝하는가?
   - P -> D -> I 순서로 튜닝. 

3. PID 제어와 시스템 동역학의 관계는?
   - 동역학 : 추력 가함 -> 드론 움직임 변화
   - PID 제어 : 원하는 드론의 움직임 설정 <- 추력 계산

4. PID 제어를 드론과 강화학습에 어떻게 활용할 수 있는가?
   - 강화학습이 상위 수준에서 목표값 설정, PID 제어를 통해 목표값 실현
