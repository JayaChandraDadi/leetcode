#include <mutex>
#include <condition_variable>
class Foo {
private:
    mutex mtx;
    condition_variable cv_second;
    condition_variable cv_third;
    int stage = 1;
public:
    Foo() {
    }

    void first(function<void()> printFirst) {
        lock_guard<mutex> lock(mtx);
        printFirst();
        stage++;
        cv_second.notify_one();
    }

    void second(function<void()> printSecond) {
        unique_lock<mutex> lock(mtx);
        while(stage!=2) {
            cv_second.wait(lock);
        }
        printSecond();
        stage++;
        cv_third.notify_one();
    }

    void third(function<void()> printThird) {
        unique_lock<mutex> lock(mtx);
        while(stage!=3) {
            cv_third.wait(lock);
        }
        printThird();
    }
};