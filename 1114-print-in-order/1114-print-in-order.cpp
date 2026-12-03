#include <semaphore>
class Foo {
private:
    binary_semaphore sem2{0};
    binary_semaphore sem3{0};
public:
    Foo() {
        
    }

    void first(function<void()> printFirst) {
        printFirst();
        sem2.release();
    }

    void second(function<void()> printSecond) {
        sem2.acquire();
        printSecond();
        sem3.release();
    }

    void third(function<void()> printThird) {
        sem3.acquire();
        printThird();
    }
};