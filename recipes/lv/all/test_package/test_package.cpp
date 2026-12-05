#include <lv/lv.hpp>

int main()
{
    lv::InitGuard init;
    auto display = lv::Display::create(64, 48);
    if (!display.get()) {
        return 1;
    }

    lv::Label::create(display.screen_active()).text("Conan");
    const bool valid = display.width() == 64 && display.height() == 48;
    display.del();
    return valid ? 0 : 1;
}
