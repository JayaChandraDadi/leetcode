#include <mutex>
#include <condition_variable>
using namespace std;
class FizzBuzz {
private:
    int n;
    bool done = false;
    mutex mtx;
    condition_variable f_cv;
    condition_variable b_cv;
    condition_variable fb_cv;
    condition_variable n_cv;
    int flag = 0;
public:
    FizzBuzz(int n) {
        this->n = n;
    }

    void fizz(function<void()> printFizz) {
        while(true) {
            unique_lock<mutex> lock(mtx);
            while(flag!=2 && !done) {
                f_cv.wait(lock);
            }
            if(done) {
                return;
            }
            printFizz();
            flag = 0;
            n_cv.notify_all();
        }
    }

    void buzz(function<void()> printBuzz) {
        while(true) {
            unique_lock<mutex> lock(mtx);
            while(flag!=1 && !done) {
                b_cv.wait(lock);
            }
            if(done) {
                return;
            }
            printBuzz();
            flag = 0;
            n_cv.notify_all();
        }
    }

	void fizzbuzz(function<void()> printFizzBuzz) {
        while(true) {
            unique_lock<mutex> lock(mtx);
            while(flag!=3 && !done) {
                fb_cv.wait(lock);
            }
            if(done) {
                return;
            }
            printFizzBuzz();
            flag = 0;
            n_cv.notify_all();
        }
    }
    void number(function<void(int)> printNumber) {
        for(int i=1;i<=n;i++) {
            unique_lock<mutex> lock(mtx);
            while(flag!=0) {
                n_cv.wait(lock);
            }
            if (i%3==0 && i%5==0) {
                flag = 3;
                fb_cv.notify_all();
            }
            else if(i%3==0 && i%5!=0) {
                flag = 2;
                f_cv.notify_all();
            }
            else if(i%3!=0 && i%5==0) {
                flag = 1;
                b_cv.notify_all();
            }
            else {
                printNumber(i);
            }
        }
        unique_lock<mutex> lock(mtx);
        while(flag!=0) {
            n_cv.wait(lock);
        }
        done = true;
        b_cv.notify_all();
        fb_cv.notify_all();
        f_cv.notify_all();
    }
};