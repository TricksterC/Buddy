#include <chrono>
#include <memory>
#include "rclcpp/rclcpp.hpp"
#include "geometry_msgs/msg/twist.hpp"

using namespace std::chrono_literals;

class CmdVelWatchdog : public rclcpp::Node
{
public:
  CmdVelWatchdog() : Node("cmd_vel_watchdog")
  {
    timeout_ = rclcpp::Duration::from_seconds(
      declare_parameter<double>("timeout_s", 0.5));

    auto qos = rclcpp::QoS(1).reliable();

    pub_ = create_publisher<geometry_msgs::msg::Twist>("cmd_vel_safe", qos);
    sub_ = create_subscription<geometry_msgs::msg::Twist>(
      "cmd_vel", qos,
      [this](const geometry_msgs::msg::Twist & msg) { on_cmd(msg); });
    timer_ = create_wall_timer(50ms, [this]() { on_timer(); });

    last_cmd_time_ = now();
  }

private:
  void on_cmd(const geometry_msgs::msg::Twist & msg)
  {
    // TODO 1: remember when this command arrived, then pass it through.
    last_cmd_time_ = now();
    pub_->publish(msg);
  }

  void on_timer()
  {
    // TODO 2: if no command for longer than timeout_, publish a zero Twist.
    auto elapsed = now() - last_cmd_time_;
    if(elapsed > timeout_){
      geometry_msgs::msg::Twist stop{};
      pub_->publish(stop);
      if(!stale_){
        RCLCPP_WARN(get_logger(), "No cmd_vel for %.2f s, stopping", timeout_.seconds());
        stale_ = true;
      } 
    }

    else if(stale_){
        RCLCPP_INFO(get_logger(), "Commands resumed");
        stale_ = false;
    }
  }

  rclcpp::Publisher<geometry_msgs::msg::Twist>::SharedPtr pub_;
  rclcpp::Subscription<geometry_msgs::msg::Twist>::SharedPtr sub_;
  rclcpp::TimerBase::SharedPtr timer_;
  rclcpp::Time last_cmd_time_;
  rclcpp::Duration timeout_{0, 0};
  bool stale_{true}; // robot boots up stopped
};

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<CmdVelWatchdog>());
  rclcpp::shutdown();
  return 0;
}
