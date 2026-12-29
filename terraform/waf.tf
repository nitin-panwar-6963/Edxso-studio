resource "aws_wafv2_web_acl" "edxso_waf" {
  name        = "edxso-waf"
  scope       = "REGIONAL"
  description = "WAF for Edxso-studio"

  default_action {
    allow {}
  }

  rule {
    name     = "AWSManagedRulesCommonRuleSet"
    priority = 1

    override_action {
      none {}
    }

    statement {
      managed_rule_group_statement {
        name        = "AWSManagedRulesCommonRuleSet"
        vendor_name = "AWS"
      }
    }

    visibility_config {
      cloudwatch_metrics_enabled = true
      metric_name                = "edxso-common-rules"
      sampled_requests_enabled   = true
    }
  }

  rule {
    name     = "RateLimitPerIP"
    priority = 2

    action {
      block {}
    }

    statement {
      rate_based_statement {
        limit              = 1000
        aggregate_key_type = "IP"
      }
    }

    visibility_config {
      cloudwatch_metrics_enabled = true
      metric_name                = "edxso-rate-limit"
      sampled_requests_enabled   = true
    }
  }

  visibility_config {
    cloudwatch_metrics_enabled = true
    metric_name                = "edxso-waf"
    sampled_requests_enabled   = true
  }

  tags = {
    Name = "edxso-waf"
  }
}

resource "aws_wafv2_web_acl_association" "edxso_waf_assoc" {
  resource_arn = aws_lb.edxso_alb.arn
  web_acl_arn  = aws_wafv2_web_acl.edxso_waf.arn
}
