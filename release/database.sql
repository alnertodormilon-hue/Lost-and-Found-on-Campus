-- 校园失物招领系统数据库脚本
-- 设置字符集
SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- 创建数据库
CREATE DATABASE IF NOT EXISTS lost_found DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE lost_found;

-- 用户表
CREATE TABLE IF NOT EXISTS `user` (
    `id` BIGINT NOT NULL AUTO_INCREMENT COMMENT '用户ID',
    `username` VARCHAR(50) NOT NULL COMMENT '用户名',
    `nickname` VARCHAR(100) NOT NULL COMMENT '昵称',
    `password` VARCHAR(255) NOT NULL COMMENT '密码',
    `avatar` VARCHAR(500) DEFAULT NULL COMMENT '头像URL',
    `role` VARCHAR(20) NOT NULL DEFAULT 'user' COMMENT '角色：user-普通用户，admin-管理员',
    `phone` VARCHAR(20) DEFAULT NULL COMMENT '手机号',
    `email` VARCHAR(100) DEFAULT NULL COMMENT '邮箱',
    `bio` VARCHAR(500) DEFAULT NULL COMMENT '个人简介',
    `status` TINYINT NOT NULL DEFAULT 1 COMMENT '状态：0-禁用，1-正常',
    `deleted` TINYINT NOT NULL DEFAULT 0 COMMENT '逻辑删除：0-未删除，1-已删除',
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    PRIMARY KEY (`id`),
    UNIQUE KEY `uk_username` (`username`),
    KEY `idx_role` (`role`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='用户表';

-- 物品发布表（失物招领）
CREATE TABLE IF NOT EXISTS `item` (
    `id` BIGINT NOT NULL AUTO_INCREMENT COMMENT '物品ID',
    `title` VARCHAR(500) NOT NULL COMMENT '标题',
    `type` VARCHAR(20) NOT NULL COMMENT '类型：lost-寻物，found-招领',
    `category` VARCHAR(50) NOT NULL COMMENT '分类',
    `location` VARCHAR(500) NOT NULL COMMENT '地点',
    `event_time` DATETIME DEFAULT NULL COMMENT '丢失/拾得时间',
    `description` TEXT COMMENT '详细描述',
    `images` VARCHAR(2000) DEFAULT NULL COMMENT '图片URL，逗号分隔',
    `status` VARCHAR(20) NOT NULL DEFAULT 'pending' COMMENT '状态：pending-进行中，resolved-已解决，rejected-已驳回',
    `is_urgent` TINYINT NOT NULL DEFAULT 0 COMMENT '是否急寻：0-否，1-是',
    `author_id` BIGINT NOT NULL COMMENT '发布者ID',
    `view_count` INT NOT NULL DEFAULT 0 COMMENT '浏览次数',
    `deleted` TINYINT NOT NULL DEFAULT 0 COMMENT '逻辑删除',
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    PRIMARY KEY (`id`),
    KEY `idx_type` (`type`),
    KEY `idx_status` (`status`),
    KEY `idx_category` (`category`),
    KEY `idx_author` (`author_id`),
    KEY `idx_created` (`created_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='物品发布表';

-- 通知消息表
CREATE TABLE IF NOT EXISTS `notification` (
    `id` BIGINT NOT NULL AUTO_INCREMENT COMMENT '通知ID',
    `user_id` BIGINT NOT NULL COMMENT '接收用户ID',
    `type` VARCHAR(20) NOT NULL COMMENT '类型：match-匹配，system-系统，audit-审核',
    `title` VARCHAR(500) NOT NULL COMMENT '标题',
    `content` TEXT COMMENT '内容',
    `related_id` BIGINT DEFAULT NULL COMMENT '关联ID（如物品ID）',
    `is_read` TINYINT NOT NULL DEFAULT 0 COMMENT '是否已读：0-未读，1-已读',
    `deleted` TINYINT NOT NULL DEFAULT 0 COMMENT '逻辑删除',
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    PRIMARY KEY (`id`),
    KEY `idx_user` (`user_id`),
    KEY `idx_type` (`type`),
    KEY `idx_read` (`is_read`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='通知消息表';

-- 插入默认管理员账号（密码：admin123）
-- BCrypt 哈希值由 bcryptjs 正确生成
INSERT INTO `user` (`username`, `nickname`, `password`, `role`, `status`, `created_at`) 
VALUES ('admin', 'Admin', '$2a$10$a9r8ms7li3tP9tslsOAy1.fQkfDS8Guvbv/X3mc/W5gR9IHEaD/iO', 'admin', 1, NOW())
ON DUPLICATE KEY UPDATE `password` = '$2a$10$a9r8ms7li3tP9tslsOAy1.fQkfDS8Guvbv/X3mc/W5gR9IHEaD/iO';

-- 插入测试用户（密码：123456）
INSERT INTO `user` (`username`, `nickname`, `password`, `role`, `status`, `created_at`) 
VALUES ('test', 'Test User', '$2a$10$SDR2zu/5by3jE2m0d6wMM.cdoCN1woxk2PJVnIsANMDMr/CQkC98e', 'user', 1, NOW())
ON DUPLICATE KEY UPDATE `password` = '$2a$10$SDR2zu/5by3jE2m0d6wMM.cdoCN1woxk2PJVnIsANMDMr/CQkC98e';

-- 插入测试数据（使用英文避免编码问题）
INSERT INTO `item` (`title`, `type`, `category`, `location`, `event_time`, `description`, `contact`, `status`, `author_id`, `created_at`) VALUES
('Lost campus card in library', 'lost', 'Campus Card', 'Library 3rd Floor', '2024-02-20 14:00:00', 'Blue card holder, name Zhang San', '13800138001', 'pending', 2, NOW()),
('Found keys in cafeteria', 'found', 'Keys', 'Cafeteria 1st Floor', '2024-02-21 12:00:00', 'Red keychain with 3 keys', '13900139001', 'pending', 2, NOW()),
('Lost black wallet in classroom', 'lost', 'Wallet', 'Building A Room 201', '2024-02-22 09:30:00', 'Contains ID card and bank cards', '13700137001', 'resolved', 2, NOW());

SET FOREIGN_KEY_CHECKS = 1;
