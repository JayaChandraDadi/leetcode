#include <mutex>
#include <condition_variable>
class ZeroEvenOdd {
private:
    int n;
    mutex mtx;
    condition_variable cv_zero;
    condition_variable cv_one;
    condition_variable cv_two;
    int flag = 0;
public:
    ZeroEvenOdd(int n) {
        this->n = n;
    }

    // printNumber(x) outputs "x", where x is an integer.
    void zero(function<void(int)> printNumber) {
        int i = 0;
        while(i<n) {
            unique_lock<mutex> lock(mtx);
            while(flag!=0) {
                cv_zero.wait(lock);
            }
            printNumber(0);
            flag = 1;
            lock.unlock();
            cv_one.notify_one();
            i+=1;
            if (i==n) {
                break;
            }
            lock.lock();
            while(flag!=0) {
                cv_zero.wait(lock);
            }
            printNumber(0);
            flag = 2;
            lock.unlock();
            cv_two.notify_one();
            i+=1;
        }
    }

    void even(function<void(int)> printNumber) {
        int i = 2;
        while(i<=n) {
            unique_lock<mutex> lock(mtx);
            while(flag!=2) {
                cv_two.wait(lock);
            }
            printNumber(i);
            flag = 0;
            lock.unlock();
            cv_zero.notify_one();
            i+=2;
        }
    }

    void odd(function<void(int)> printNumber) {
        int i = 1;
        while(i<=n) {
            unique_lock<mutex> lock(mtx);
            while(flag!=1) {
                cv_one.wait(lock);
            }
            printNumber(i);
            flag = 0;
            lock.unlock();
            cv_zero.notify_one();
            i+=2;
        }
    }
};