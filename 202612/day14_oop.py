# source .venv/bin/activate

class Request :
    def __init__(self, id, status):     # __init__ : 초기화 메서드 -> 인스턴스가 생성된 후 초기상태를 설정하는 특수 메서드 
        self.id = id
        self.status = status
    
    def approve(self):
        self.status = "approved"
    
    def reject(self):
        self.status = "rejected"


if __name__ == "__main__":
    r1 = Request(1, "pending")
    r2 = Request(2, "pending")

    r1.approve()
    
    assert r1.status == "approved"
    assert r2.status == "pending"

    r2.reject()
    
    result = r1.approve()

    print(r1.status)
    print(result)
    
    print(r1.id, r1.status)
    print(r2.id, r2.status)
    
    assert r1.status == "approved"
    assert r2.status == "rejected"



# r = Request(1, "pending") 
# -> class Request의 인스턴스 r을 생성하고, id=1, status="pending"으로 초기화
# self.id = id => 오른쪽 id는 __init__ 메서드에서 전달받은 매개변수를 의미
# self.id      => 왼쪽 self.id는 인스턴스 변수 id를 의미
# self : r1이 참조하는 객체 자체를 가리킨다.

# r : Request 클래스의 인스턴스, 초기화이후 변수 r이 객체를 참조함 
# r.approve() : 메서드 호출 

# 1. r2 = Request(102, "pending") -> 메모리에 새로운 Request 객체를 생성하고, id=102, status="pending"으로 초기화
# 2. r2 -> 생성된 객체를 참조하도록 변수 r2에 연결
#       => r2는 객체 자체가 아니라 객체를 가리키는 변수의 이름
#       => r2라는 변수를 통해 메모리에 생성된 객체에 접근한다. => 참조(Reference)라고 한다. 
# 3. r2.approve() : r2가 참조하는 객체의 approve 메서드를 호출
#       Pyhon은 메서드 호출 시 r2가 참조하는 객체를 self라는 매개변수에 자동으로 전달한다.

# 메서드 외부에서 볼때는 r2, 메서드 내부에서 볼때는 self => 동일한 Request 객체를 가리킨다.




