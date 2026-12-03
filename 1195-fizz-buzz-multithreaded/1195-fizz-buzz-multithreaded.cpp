#include <mutex>
#include <condition_variable>
class FizzBuzz {
private:
    int n;
    int flag = 0;
    mutex mtx;
    condition_variable cv_number;
    condition_variable f_cv;
    condition_variable b_cv;
    condition_variable fb_cv;
    bool done = false;
public:
    FizzBuzz(int n) {
        this->n = n;
    }

    // printFizz() outputs "fizz".
    void fizz(function<void()> printFizz) {
        while(true) {
            unique_lock<mutex> lock(mtx);
            while(flag!=1 && !done) {
                f_cv.wait(lock);
            }
            if (done) {
                return;
            }
            printFizz();
            flag = 0;
            lock.unlock();
            cv_number.notify_all();
        }
    }

    // printBuzz() outputs "buzz".
    void buzz(function<void()> printBuzz) {
        while(true) {
            unique_lock<mutex> lock(mtx);
            while(flag!=2 && !done) {
                b_cv.wait(lock);
            }
            if (done) {
                return;
            }
            printBuzz();
            flag = 0;
            lock.unlock();
            cv_number.notify_all();
        }
    }

    // printFizzBuzz() outputs "fizzbuzz".
	void fizzbuzz(function<void()> printFizzBuzz) {
        while(true) {
            unique_lock<mutex> lock(mtx);
            while(flag!=3 && !done) {
                fb_cv.wait(lock);
            }
            if (done) {
                return; 
            }
            printFizzBuzz();
            flag = 0;
            lock.unlock();
            cv_number.notify_all();
        }
    }

    // printNumber(x) outputs "x", where x is an integer.
    void number(function<void(int)> printNumber) {
        for(int i=1;i<=n;i++) {
            unique_lock<mutex> lock(mtx);
            while(flag!=0) {
                cv_number.wait(lock);
            }
            if (i%3!=0 && i%5!=0) {
                printNumber(i);
            }
            else if (i%3==0 && i%5!=0) {
                flag = 1;
                f_cv.notify_one();
            }
            else if (i%3!=0 && i%5==0) {
                flag = 2;
                b_cv.notify_one();
            }
            else {
                flag = 3;
                fb_cv.notify_one();
            }
            lock.unlock();
        }
        unique_lock<mutex> lock(mtx);
        while(flag!=0) {
            cv_number.wait(lock);
        }
        done = true;
        lock.unlock();
        f_cv.notify_one();
        b_cv.notify_one();
        fb_cv.notify_one();
    }
};