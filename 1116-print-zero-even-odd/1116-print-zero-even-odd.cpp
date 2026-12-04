#include <mutex>
#include <condition_variable>
#include <semaphore>
class ZeroEvenOdd {
private:
    int n;
    binary_semaphore sem1{1};
    binary_semaphore sem2{0};
    binary_semaphore sem3{0};
public:
    ZeroEvenOdd(int n) {
        this->n = n;
    }

    // printNumber(x) outputs "x", where x is an integer.
    void zero(function<void(int)> printNumber) {
        for(int i=0;i<n;i++) {
            sem1.acquire();
            printNumber(0);
            if (i%2==0) {
                sem2.release();
            }
            else {
                sem3.release();
            } 
        }
    }

    void even(function<void(int)> printNumber) {
         for(int i=2;i<=n;i+=2) {
            sem3.acquire();
            printNumber(i);
            sem1.release();
        }
    }

    void odd(function<void(int)> printNumber) {
        for(int i=1;i<=n;i+=2) {
            sem2.acquire();
            printNumber(i);
            sem1.release();
        }
    }
};