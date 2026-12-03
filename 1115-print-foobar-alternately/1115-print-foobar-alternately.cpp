#include <mutex>
#include <condition_variable>
class FooBar {
private:
    int n;
    mutex mtx;
    condition_variable cv_foo;
    condition_variable cv_bar;
    int flag = 0;

public:
    FooBar(int n) {
        this->n = n;
    }

    void foo(function<void()> printFoo) {
        
        for (int i = 0; i < n; i++) {
            unique_lock<mutex> lock(mtx);
            while(flag!=0) {
                cv_foo.wait(lock);
            }
        	printFoo();
            flag = 1;
            lock.unlock();
            cv_bar.notify_one();
        }
    }

    void bar(function<void()> printBar) {
        
        for (int i = 0; i < n; i++) {
            unique_lock<mutex> lock(mtx);
            while(flag!=1) {
                cv_bar.wait(lock);
            }
        	printBar();
            flag = 0;
            lock.unlock();
            cv_foo.notify_one();
        }
    }
};