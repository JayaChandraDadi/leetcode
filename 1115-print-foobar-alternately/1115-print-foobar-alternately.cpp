#include <semaphore>
class FooBar {
private:
    int n;
    binary_semaphore sem1{1};
    binary_semaphore sem2{0};
public:
    FooBar(int n) {
        this->n = n;
    }

    void foo(function<void()> printFoo) {
        
        for (int i = 0; i < n; i++) {
            sem1.acquire();
        	printFoo();
            sem2.release();
        }
    }

    void bar(function<void()> printBar) {
        
        for (int i = 0; i < n; i++) {
            sem2.acquire();
        	printBar();
            sem1.release();
        }
    }
};